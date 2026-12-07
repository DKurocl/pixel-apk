"""Inspect tracked files for private captures, signing material and credential patterns."""
import re
import subprocess
from pathlib import PurePosixPath

SIGNATURES = [
    re.compile(rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"),
    re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{60,}|AKIA[A-Z0-9]{16}|AIza[0-9A-Za-z_-]{35})\b"),
    re.compile(rb"://[^/\s:@]+:[^/\s@]+@[A-Za-z0-9.-]+"),
]
PRIVATE_EXT = {".jks", ".keystore", ".p12", ".pfx", ".key", ".apk", ".aab", ".apks", ".zip", ".mp4", ".mov", ".webm", ".perfetto-trace"}
IMAGE = re.compile(r"\.(?:png|jpe?g|webp|gif|heic|avif)$", re.I)
ICON = re.compile(r"\.(?:agents|claude)/skills/pixel-apk/assets/icons/[\w-]+/(?:color|mono)\.png$")
def problems(path, data):
    p = PurePosixPath(path)
    if p.suffix.lower() in PRIVATE_EXT or p.name in {"local.properties","key.properties",".env","google-services.json","adbkey"} or p.name.startswith(".env."):
        yield "private input or build output"
    if (IMAGE.search(path) or data.startswith((b"\x89PNG\r\n\x1a\n",b"\xff\xd8\xff"))) and not ICON.fullmatch(path):
        yield "image requires public provenance review"
    if any(pattern.search(data) for pattern in SIGNATURES):
        yield "credential pattern"
def main():
    index = subprocess.check_output(["git","ls-files","-s","-z"]).split(b"\0")
    failures = []
    with subprocess.Popen(["git","cat-file","--batch"],stdin=subprocess.PIPE,stdout=subprocess.PIPE) as git:
        for entry in filter(None,index):
            meta,path = entry.split(b"\t",1)
            oid = meta.split()[1]
            git.stdin.write(oid+b"\n")
            git.stdin.flush()
            size = int(git.stdout.readline().split()[2])
            blob = git.stdout.read(size)
            git.stdout.read(1)
            filename=path.decode("utf-8")
            failures.extend((filename,kind) for kind in problems(filename,blob))
        git.stdin.close()
    for filename,kind in failures: print(f"{kind}: {filename}")
    if failures: raise SystemExit(1)
    print("Tracked publication inputs checked.")
if __name__=="__main__":
    main()
