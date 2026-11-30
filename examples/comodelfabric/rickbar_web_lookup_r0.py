"""rickBar opt-in web lookup R0 (W09, 2026-11-30).

Off unless the user ticks it for one question AND a search provider is configured.
Only the user's question (trimmed) leaves X2 - never conversation history.
Provider: a SearXNG-compatible JSON endpoint named in rickbar_r2_models.json:
  {"web": {"kind": "searxng", "url": "http://127.0.0.1:8888"}}
A loopback SearXNG keeps the provider on X2; the search engines it queries still see the question.
"""
import json, pathlib, urllib.parse, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
MAX_QUERY = 300
MAX_RESULTS = 5


def load_config(path=None):
    p = pathlib.Path(path) if path else HERE / "rickbar_r2_models.json"
    try:
        web = json.loads(p.read_text(encoding="utf-8")).get("web") or {}
    except (OSError, ValueError):
        return None
    if web.get("kind") == "searxng" and str(web.get("url", "")).startswith(("http://", "https://")):
        return {"kind": "searxng", "url": web["url"].rstrip("/")}
    return None


def search(query, config, timeout=8, opener=urllib.request.urlopen):
    if not config:
        return {"status": "WEB_NOT_CONFIGURED", "results": [],
                "why": "No search provider is set up on X2, so the question was answered without the web."}
    q = " ".join(str(query).split())[:MAX_QUERY]
    if not q:
        return {"status": "WEB_EMPTY_QUERY", "results": [], "why": "Nothing to look up."}
    url = config["url"] + "/search?" + urllib.parse.urlencode({"q": q, "format": "json"})
    try:
        with opener(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=timeout) as r:
            data = json.loads(r.read().decode("utf-8", "replace"))
    except Exception as e:  # network, HTTP, JSON: all mean "no web this time"
        return {"status": "WEB_UNAVAILABLE", "results": [], "provider": config["url"],
                "why": "The search provider did not answer (" + type(e).__name__ + "); answered without the web."}
    out = []
    for item in (data.get("results") or [])[:MAX_RESULTS]:
        u = str(item.get("url", ""))
        if not u.startswith(("http://", "https://")):
            continue
        out.append({"title": str(item.get("title", ""))[:200], "url": u[:500],
                    "snippet": " ".join(str(item.get("content", "")).split())[:400]})
    return {"status": "OK" if out else "WEB_NO_RESULTS", "results": out, "provider": config["url"],
            "query_sent": q}


def context_block(found):
    if not found or not found.get("results"):
        return ""
    lines = ["[rickBar note, not from the user] Web results fetched for this question only. They may be wrong or out of date. "
             "Cite them as [1], [2]... when you use them; say so if they do not answer the question."]
    for i, r in enumerate(found["results"], 1):
        lines.append("[%d] %s - %s\n    %s" % (i, r["title"], r["url"], r["snippet"]))
    return "\n".join(lines) + "\n"
