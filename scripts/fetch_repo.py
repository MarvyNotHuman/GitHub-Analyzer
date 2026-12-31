#!/usr/bin/env python3
"""Shallow-clone a GitHub link and print an overview. Stdlib + git only."""
import collections, os, re, subprocess, sys, tempfile, urllib.request

SKIP = {".git", "node_modules", "vendor", "dist", "build", "__pycache__", ".venv", "target"}
KEY = re.compile(r"^(readme.*|package\.json|pyproject\.toml|requirements.*\.txt|go\.mod|cargo\.toml|"
                 r"pom\.xml|build\.gradle.*|composer\.json|gemfile|dockerfile|docker-compose.*|makefile)$", re.I)

def git(*args, cwd=None):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_LFS_SKIP_SMUDGE="1")
    r = subprocess.run(["git", "-c", "core.symlinks=false", *args], cwd=cwd, env=env,
                       capture_output=True, text=True, timeout=240)
    if r.returncode:
        sys.exit("git error: " + r.stderr.strip())
    return r.stdout.strip()

def parse(url):
    m = re.match(r"^(?:(?:https?://)?(?:www\.)?github\.com/|git@github\.com:)?"
                 r"([\w.-]+)/([\w.-]+?)(?:\.git)?(?:/([^?#]*))?/?(?:[?#].*)?$", url.strip())
    if not m or m[1].startswith("-"):
        sys.exit("Not a recognised GitHub link")
    return m[1], m[2], [p for p in (m[3] or "").split("/") if p]

def main():
    if len(sys.argv) != 2:
        sys.exit("usage: fetch_repo.py <github-url>")
    owner, repo, rest = parse(sys.argv[1])
    remote = f"https://github.com/{owner}/{repo}.git"
    base = tempfile.mkdtemp(prefix="ghrepo-")
    dest = os.path.join(base, repo)
    git("clone", "--depth", "1", "--quiet", "--", remote, dest)
    kind, tail, sub = (rest[0] if rest else ""), rest[1:], ""
    ref = None
    if kind in ("tree", "blob") and tail:
        # branch names may contain "/", so take the longest matching ref
        names = {l.split("\t")[1].split("/", 2)[2] for l in git("ls-remote", "--heads", "--tags", remote).splitlines()}
        n = next((i for i in range(len(tail), 0, -1) if "/".join(tail[:i]) in names), 1)
        ref, sub = "/".join(tail[:n]), "/".join(tail[n:])
    elif kind == "commit" and tail:
        ref = tail[0]
    elif kind == "pull" and tail and tail[0].isdigit():
        ref = f"pull/{tail[0]}/head"
    if ref:
        if ref.startswith("-"):
            sys.exit("Invalid ref")
        git("fetch", "--depth", "1", "--quiet", "origin", ref, cwd=dest)
        git("checkout", "--quiet", "FETCH_HEAD", cwd=dest)

    print("PATH:", dest)
    print("COMMIT:", git("log", "-1", "--format=%h %ci %s", cwd=dest))
    if sub:
        print("FOCUS:", os.path.join(dest, sub))
    if kind == "pull" and ref:
        out = os.path.join(base, f"pr-{tail[0]}.diff")
        try:
            urllib.request.urlretrieve(f"https://github.com/{owner}/{repo}/pull/{tail[0]}.diff", out)
            print("DIFF:", out)
        except OSError as e:
            print("DIFF unavailable:", e)

    files = []
    for root, dirs, names in os.walk(dest):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        files += [os.path.relpath(os.path.join(root, f), dest) for f in sorted(names)]
    types = collections.Counter(os.path.splitext(f)[1] or "(none)" for f in files)
    print("FILES:", len(files), "| TYPES:", ", ".join(f"{k}={v}" for k, v in types.most_common(10)))
    keys = [f for f in files if KEY.match(os.path.basename(f))]
    print("KEY FILES:", ", ".join(sorted(keys, key=lambda f: f.count(os.sep))[:25]))
    shallow = sorted(files, key=lambda f: (f.count(os.sep), f))
    print("TREE (shallowest first):", *sorted(shallow[:200]), sep="\n  ")
    if len(files) > 200:
        print(f"  ... {len(files) - 200} more files")

if __name__ == "__main__":
    main()
