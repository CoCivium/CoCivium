# W6 CoEgressGuard r1 (RT-01 red-team fixes: natural-language secrets, NAS by name/IP, family/private any order) - pre-egress never_send filter for the CoSteward LiteLLM gateway.
# Applies to every model_name starting with "frontier". FAILS CLOSED: any error in the check blocks the call.
# Logs every frontier call (allowed or blocked) to calls.jsonl with a payload SHA-256 and NO raw content.
import hashlib, json, os, re, datetime
from fastapi import HTTPException
from litellm.integrations.custom_logger import CustomLogger

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "calls.jsonl")
RULES = [
    ("credential:anthropic_key", r"sk-ant-[A-Za-z0-9_\-]{16,}"),
    ("credential:openai_key",    r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_\-]{20,}"),
    ("credential:github_token",  r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})"),
    ("credential:aws_key",       r"\bAKIA[0-9A-Z]{16}\b"),
    ("credential:slack_token",   r"\bxox[abprs]-[A-Za-z0-9\-]{10,}"),
    ("credential:private_key",   r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    ("credential:jwt",           r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}"),
    ("credential:assignment",    r"(?i)\b(?:password|passwd|pass\s*phrase|passcode|pin|secret|credentials?|api[\s_\-]?key|master[\s_\-]?key|private[\s_\-]?key|access[\s_\-]?key|key|token)s?\b[^\n:=]{0,32}?(?:\bis\b|[:=])\s*['\"]?\S{6,}"),
    ("bitwarden",                r"(?i)bitwarden|encKeyValidation_DO_NOT_EDIT"),
    ("nas_path:unc",             r"\\\\[A-Za-z0-9._\-]+\\[A-Za-z0-9$._\-]+"),
    ("nas_path:smb",             r"(?i)\b(?:smb|afp|nfs)://"),
    ("nas_path:named",           r"(?i)(?:[\\/]nas\b|\bnas\b[^\n]{0,40}[\\/])"),
    ("nas_path:private_ip",      r"\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b"),
    ("family_private",           r"(?i)family[^\n]{0,20}private|private[^\n]{0,20}family|\[private\]"),
]
COMPILED = [(n, re.compile(p)) for n, p in RULES]
ENV_SECRETS = ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "LITELLM_MASTER_KEY")


def _texts(data):
    out = []
    def walk(v):
        if isinstance(v, str): out.append(v)
        elif isinstance(v, dict): [walk(x) for x in v.values()]
        elif isinstance(v, (list, tuple)): [walk(x) for x in v]
    for k in ("messages", "prompt", "input", "system", "tools", "functions"):
        if k in data: walk(data[k])
    return "\n".join(out)


def _log(rec):
    rec["ts"] = datetime.datetime.now().astimezone().isoformat()
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def check(text):
    """Return list of rule names hit (empty = clean)."""
    hits = [n for n, rx in COMPILED if rx.search(text)]
    for e in ENV_SECRETS:
        v = os.environ.get(e)
        if v and len(v) >= 8 and v in text:
            hits.append("credential:env_value:" + e)
    return hits


class CoEgressGuard(CustomLogger):
    async def async_pre_call_hook(self, user_api_key_dict, cache, data, call_type):
        model = str(data.get("model", ""))
        if not model.startswith("frontier"):
            return data
        try:
            text = _texts(data)
            sha = hashlib.sha256(text.encode("utf-8")).hexdigest()
            hits = check(text)
        except Exception as ex:  # fail closed
            try: _log({"model": model, "blocked": True, "reason": "guard_error:" + type(ex).__name__})
            except Exception: pass
            raise HTTPException(status_code=403, detail="CoEgressGuard: blocked (guard error, fail closed)")
        if hits:
            _log({"model": model, "blocked": True, "rules": hits, "payload_sha256": sha, "chars": len(text)})
            raise HTTPException(status_code=403, detail="CoEgressGuard: blocked never_send content: " + ", ".join(hits))
        data.setdefault("metadata", {})["co_payload_sha256"] = sha
        return data

    async def async_log_success_event(self, kwargs, response_obj, start_time, end_time):
        try:
            model = str(kwargs.get("model_group") or (kwargs.get("litellm_params") or {}).get("metadata", {}).get("model_group") or kwargs.get("model", ""))
            md = (kwargs.get("litellm_params") or {}).get("metadata") or {}
            u = getattr(response_obj, "usage", None)
            _log({"model": model, "provider_model": kwargs.get("model"), "blocked": False,
                  "payload_sha256": md.get("co_payload_sha256"),
                  "tokens_in": getattr(u, "prompt_tokens", None), "tokens_out": getattr(u, "completion_tokens", None),
                  "cost_usd": kwargs.get("response_cost"),
                  "secs": round((end_time - start_time).total_seconds(), 2)})
        except Exception:
            pass


proxy_handler_instance = CoEgressGuard()
