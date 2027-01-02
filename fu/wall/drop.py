"""Drop anything on the wall: files, a folder, a zip, a cat picture. rick, 2 January 2027: "cant drag any thing i like into here, eh?"
It is copied into the wall's own folder on this computer, and stays there. Nothing is run, and nothing is sent. A zip is listed and not opened up."""
import os, re, time, uuid, zipfile
from html import unescape
from pathlib import Path

MOST, MANY = 2 * 1024 ** 3, 3000          # one file; the files in one drop
SHOW = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp"}
KIND = [("picture", {*SHOW, ".bmp", ".heic", ".tif", ".tiff", ".svg"}), ("film", {".mp4", ".mov", ".mkv", ".avi", ".webm", ".wmv"}), ("sound", {".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"}), ("piece of writing", {".txt", ".md", ".doc", ".docx", ".odt", ".rtf", ".pdf", ".epub", ".ppt", ".pptx"}), ("table", {".csv", ".xls", ".xlsx", ".ods"}), ("page or program", {".html", ".js", ".py", ".ps1", ".css", ".json", ".c", ".cs", ".java", ".lisp", ".ts"}), ("zip", {".zip"})]
BAD = re.compile(r'[<>:"|?*\x00-\x1f]'); DEVICE = re.compile(r"^(con|prn|aux|nul|com\d|lpt\d)(\.|$)", re.I)


def safe(rel):
    """A name that cannot climb out of the folder, and that Windows will take."""
    out = []
    for p in str(rel).replace("\\", "/").split("/"):
        p = BAD.sub("_", p).strip(" .")[-120:]
        if p: out.append("_" + p if DEVICE.match(p) else p)
    return "/".join(out[-8:]) or "unnamed"


def size(n):
    for u in ("bytes", "KB", "MB", "GB"):
        if n < 1000 or u == "GB": return f"{n:.0f} {u}" if u == "bytes" or n >= 10 else f"{n:.1f} {u}"
        n /= 1000


def kinds(names):
    c = {}
    for n in names: k = next((k for k, e in KIND if Path(n).suffix.lower() in e), "other file"); c[k] = c.get(k, 0) + 1
    plural = {"piece of writing": "pieces of writing", "page or program": "pages or programs"}
    return ", ".join(f"{n} {k if n == 1 else plural.get(k, k + 's')}" for k, n in sorted(c.items(), key=lambda x: -x[1]))


def words(f, most=1500):
    """The first words of a piece of writing, if they can be had without opening another program."""
    try:
        e = f.suffix.lower()
        if e in (".txt", ".md"): t = f.read_bytes()[:20000].decode("utf-8", "replace")
        elif e in (".docx", ".odt"):
            with zipfile.ZipFile(f) as z:
                i = z.getinfo("word/document.xml" if e == ".docx" else "content.xml")
                if i.file_size > 30_000_000: return ""
                t = unescape(re.sub(r"<[^>]+>", "", re.sub(r"</(w|text):(p|h)>", "\n", z.read(i).decode("utf-8", "replace"))))
        else: return ""
        return " ".join(t.split())[:most]
    except Exception: return ""


class Drop:
    def __init__(self, wall_folder): self.dir = Path(wall_folder) / "drops"

    def begin(self): return time.strftime("%Y-%m-%d_%H%M_") + uuid.uuid4().hex[:6]

    def folder(self, name):
        if not re.fullmatch(r"\d{4}-\d\d-\d\d_\d{4}_[0-9a-f]{6}", name): raise ValueError("no such drop")
        return self.dir / name

    def put(self, drop, rel, stream, length):
        d = self.folder(drop); f = d / safe(rel)
        if length > MOST or not f.resolve().is_relative_to(d.resolve()) or d.exists() and sum(1 for x in d.rglob("*") if x.is_file()) >= MANY: raise ValueError("too much")
        f.parent.mkdir(parents=True, exist_ok=True)
        while f.exists(): f = f.with_name(f.stem + "_" + f.suffix)
        part = f.with_name(f.name + ".part"); left = length
        try:
            with open(part, "wb") as o:
                while left:
                    b = stream.read(min(left, 1 << 20))
                    if not b: raise ValueError("cut off")
                    o.write(b); left -= len(b)
            os.replace(part, f)
        finally: part.unlink(missing_ok=True)

    def files(self, drop): d = self.folder(drop); return sorted(f for f in d.rglob("*") if f.is_file() and f.suffix != ".part") if d.exists() else []

    def tell(self, drop):
        """What came, in plain words, counted by a program and not by an AI."""
        d, F = self.folder(drop), self.files(drop); L = [f"Kept: {kinds([f.name for f in F])}, {size(sum(f.stat().st_size for f in F))}."]
        for f in [f for f in F if f.suffix.lower() == ".zip"][:3]:
            try:
                with zipfile.ZipFile(f) as z: N = [i.filename for i in z.infolist() if not i.is_dir()]
                L.append(f"Inside {f.name}: {kinds(N)}. " + "; ".join(Path(n).name for n in N[:12]) + ("; and more" if len(N) > 12 else "") + ".")
            except Exception: L.append(f"{f.name} can't be read as a zip.")
        w = next((t for f in F if (t := words(f, 220))), "")
        if w: L.append("It begins: \u201c" + (w.rsplit(" ", 1)[0] + " \u2026" if len(w) >= 220 else w) + "\u201d")
        return "\n".join(L) + f"\nIt's on this PC, in {d}. Nothing was sent, and nothing was run."

    def pictures(self, drop): d = self.folder(drop); return [f.relative_to(d).as_posix() for f in self.files(drop) if f.suffix.lower() in SHOW and f.stat().st_size < 40_000_000][:6]

    def picture(self, drop, rel):
        d = self.folder(drop); f = (d / rel).resolve()
        if not f.is_relative_to(d.resolve()) or f.suffix.lower() not in SHOW or not f.is_file(): raise ValueError("not a picture")
        return f.read_bytes(), SHOW[f.suffix.lower()]
