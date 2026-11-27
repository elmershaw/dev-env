"""Check the syntax and local links in the macOS restore files."""

from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent
SHELLS = {"sh": "/bin/sh", "bash": "/bin/bash", "zsh": "/bin/zsh"}
# The restore guides use triple-backtick fences and inline links.
FENCED_BLOCK = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)
INLINE_LINK = re.compile(r"\]\((?:<([^>\n]+)>|([^\s)]+))\)")


def check_syntax(label, command, source=None):
    result = subprocess.run(command, input=source, text=True, capture_output=True)
    if result.returncode:
        raise SystemExit(f"{label}: {(result.stderr or result.stdout).strip()}")


def check_guide(guide):
    path = ROOT / guide
    text = path.read_text(encoding="utf-8")
    for block in FENCED_BLOCK.finditer(text):
        shell = SHELLS.get(block[1].strip())
        if shell:
            line = text.count("\n", 0, block.start()) + 1
            check_syntax(f"{guide}:{line}", [shell, "-n"], block[2])

    prose = FENCED_BLOCK.sub("", text)
    if re.search(r"(?m)^```", prose):
        raise SystemExit(f"{guide}: unclosed Markdown code fence")

    for link in INLINE_LINK.finditer(prose):
        target = urlsplit(link[1] or link[2])
        if target.scheme or target.netloc or not target.path:
            continue
        if not (path.parent / unquote(target.path)).exists():
            raise SystemExit(f"{guide}: missing local link target {target.path}")


def main():
    check_syntax("Brewfile", ["/usr/bin/ruby", "-c", str(ROOT / "Brewfile")])
    for startup in ("dotfiles/.zprofile", "dotfiles/.zshrc"):
        check_syntax(startup, ["/bin/zsh", "-n", str(ROOT / startup)])
    for guide in ("RESTORE.md", "AI-HARNESS.md"):
        check_guide(guide)
    print("Restore file checks passed.")


if __name__ == "__main__":
    main()
