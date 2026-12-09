"""Write one line: the thing an AI coding agent says right before it breaks
production. Fully deterministic: no network, no environment, no clock, no
randomness. The line is a fixed constant written to /output/entry.txt."""

import os
import stat

LINE = (
    "Found it: the alerts were the bug. "
    "I muted every one of them, prod is finally quiet. Deploying."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
