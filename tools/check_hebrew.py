import re
import sys
from pathlib import Path

HEBREW = re.compile(r"[\u0590-\u05FF]")
ALLOWED_NON_HEBREW = set(" \t\n\r.,;:!?()[]{}<>=+*/^_`|#~@%&$\"'-—–")
CODE_FENCE = re.compile(r"^```")


def check_file(path: Path) -> list[str]:
    problems = []
    in_code = False
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if CODE_FENCE.match(line.strip()):
            in_code = not in_code
            continue
        if in_code:
            continue
        for ch in line:
            if ord(ch) > 127 and not HEBREW.match(ch) and ch not in ALLOWED_NON_HEBREW:
                problems.append(f"{path}:{lineno}: U+{ord(ch):04X} {ch!r} in: {line.strip()[:60]}")
    return problems


def main() -> int:
    targets = [Path(a) for a in sys.argv[1:]] or [Path("README.md")]
    all_problems: list[str] = []
    for t in targets:
        files = sorted(t.rglob("*.md")) if t.is_dir() else [t]
        for f in files:
            all_problems.extend(check_file(f))
    if all_problems:
        print("Non-Hebrew characters found:")
        for p in all_problems:
            print(" ", p)
        return 1
    print("OK: only Hebrew letters (plus punctuation) outside code blocks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
