import subprocess, sys
wt = sys.argv[1]
files = subprocess.run(["git", "-C", wt, "diff", "--name-only"], capture_output=True).stdout.decode().split()
def body(b):
    i = b.lower().find(b"</head>"); return (b if i < 0 else b[i + 7:]).replace(b"\r\n", b"\n").strip()
bad = []
for f in files:
    old = subprocess.run(["git", "-C", wt, "show", "origin/main:" + f], capture_output=True).stdout
    new = open(wt + "/" + f, "rb").read()
    if body(old) != body(new): bad.append(f)
    if len(old) and len(new) - len(old) > 4000: print("large growth:", f, len(new) - len(old))
print(f"pages checked: {len(files)}  body changed: {len(bad)}"); [print("  BODY DIFF:", x) for x in bad[:10]]
