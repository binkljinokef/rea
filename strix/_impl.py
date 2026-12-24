import sys, re, pathlib, hashlib
def scan_file(p):
    t=p.read_text(errors="ignore")
    hits=[]
    for pat,name in [(r"eval\(|exec\(","dynamic-eval"),(r"subprocess|os\.system","shell-exec"),(r"SELECT .*\+|f\".*SELECT","sql-concat"),(r"pickle\.loads|yaml\.load\(","unsafe-deser"),(r"verify=False","tls-verify-off")]:
        if re.search(pat,t): hits.append(name)
    return hits
def main():
    a=sys.argv[1:]; root=pathlib.Path(a[-1] if a else ".")
    if not root.exists(): print("path not found:", root); return
    files=[root] if root.is_file() else [p for p in root.rglob("*") if p.is_file() and p.suffix in (".py",".js",".ts",".go",".java",".php",".rb",".rs")]
    n=0
    for f in files[:200]:
        h=scan_file(f)
        if h: print(f"{f}: {', '.join(h)}"); n+=1
    print(f"scanned {len(files)} files, {n} with candidates")
