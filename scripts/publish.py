"""Publish a pristine PA-Net snapshot to a NEW public GitHub repository only."""
import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


MANIFEST = "release-files.txt"


def snapshot(root: Path) -> dict[str, bytes]:
    """Freeze the exact allowlisted bytes before making any Git or network calls."""
    root = root.resolve()

    def read(name):
        path = root / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Missing file or symlink: {name}")
        return path.read_bytes()

    files = {MANIFEST: read(MANIFEST)}
    seen = {MANIFEST}
    for line in files[MANIFEST].decode("utf-8").splitlines():
        entry = re.fullmatch(r"([a-f0-9]{64})  ([\w.+/-]+)", line)
        if not entry:
            raise ValueError(f"Expected SHA256, two spaces and relative path in {MANIFEST}")
        digest, name = entry.groups()
        parts = name.casefold().split("/")
        if (any(p in ("", ".", "..", ".git") or p.endswith(".") for p in parts)
                or name.casefold() in seen):
            raise ValueError(f"Unsafe or duplicate entry: {name}")
        seen.add(name.casefold())
        data = read(name)
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Changed release file: {name}")
        files[name] = data
    if not {"README.md", "LICENSE"}.issubset(files):
        raise ValueError("Missing public README.md or LICENSE")
    return files


def run(directory, *args):
    # Never inherit GIT_DIR, a parent worktree or a different GitHub host.
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GH_HOST="github.com", GH_PROMPT_DISABLED="1", GIT_TERMINAL_PROMPT="0")
    return subprocess.run(args, cwd=directory, env=env, check=True, stdout=subprocess.PIPE,
                          text=True, encoding="utf-8", errors="replace").stdout.strip()


def publish(files):
    with tempfile.TemporaryDirectory(prefix="pa-net-release-") as tmp:
        owner = run(tmp, "gh", "api", "user", "--jq", ".login")
        if not re.fullmatch("[a-zA-Z0-9-]+", owner):
            raise ValueError("Check the active account with gh auth status")
        repo = f"{owner}/pa-net"
        for name, data in files.items():
            dest = Path(tmp) / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)

        run(tmp, "git", "init", "-q", "-b", "main")
        run(tmp, "git", "config", "core.autocrlf", "false")
        run(tmp, "git", "config", "user.name", owner)
        run(tmp, "git", "config", "user.email", f"{owner}@users.noreply.github.com")
        run(tmp, "git", "add", "--force", "--", ".")
        run(tmp, "git", "commit", "--no-gpg-sign", "-qm", "Initial PA-Net release")
        head = run(tmp, "git", "rev-parse", "HEAD")
        print(f"Creating https://github.com/{repo} as a PUBLIC repository...", flush=True)
        # gh creates first and fails if the name exists. Never run a standalone git push.
        run(tmp, "gh", "repo", "create", repo, "--public", "--source=.",
            "--remote=origin", "--push")
        visibility = run(tmp, "gh", "api", f"repos/{repo}", "--jq", ".visibility")
        sha = run(tmp, "gh", "api", f"repos/{repo}/commits/main", "--jq", ".sha")
        if visibility != "public" or sha != head:
            raise ValueError("Could not confirm public visibility and the main commit")
        print(f"Verified https://github.com/{repo} at {sha}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--publish", action="store_true",
                        help="create public pa-net under the current gh account")
    args = parser.parse_args()
    try:
        files = snapshot(Path(__file__).resolve().parents[1])
        print(f"Verified {len(files)} release files including {MANIFEST}.")
        if args.publish:
            publish(files)
        else:
            print("Dry run only. Check gh auth status, then use --publish to create public pa-net.")
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"Stopped: {exc}", file=sys.stderr)
        if args.publish:
            print("Check gh auth status and the repository before retrying. "
                  "An existing repository will never be overwritten.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
