"""Run the CI checks in order and write a Markdown report."""

import shlex
import subprocess
import sys
from pathlib import Path

STEPS = (
    (
        "1. Black — src, tests, scripts, whitelist",
        "black --check --diff src tests scripts vulture_whitelist.py",
        (0,),
    ),
    ("2. Flake8 — src", "flake8 src --extend-ignore=CCR001", (0,)),
    (
        "3. Cognitive complexity — src",
        "flake8 src --select=CCR001 --max-cognitive-complexity=7",
        (0,),
    ),
    ("4. Pyrefly — src", "pyrefly check --config pyrefly.toml", (0,)),
    ("5a. Vulture — src", "vulture src vulture_whitelist.py", (0,)),
    ("5b. Vulture — tests (diagnostic)", "vulture tests", (0, 3)),
    ("6a. Bandit — src", "bandit -r src", (0,)),
    ("6b. Bandit — tests (diagnostic)", "bandit -r tests", (0, 1)),
    ("7. Pytest — full suite", "pytest", (0,)),
)


def main():
    report = Path(sys.argv[1])
    report.write_text("# Static analysis and tests\n", encoding="utf-8")
    for title, command, accepted in STEPS:
        print(f"\n{title}\n$ {command}", flush=True)
        result = subprocess.run(
            shlex.split(command),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            check=False,
        )
        print(result.stdout, end="")
        print(f"Exit code: {result.returncode}", flush=True)
        # Indented Markdown blocks keep arbitrary tool output literal.
        output = "".join(f"    {line}\n" for line in result.stdout.splitlines())
        with report.open("a", encoding="utf-8") as file:
            file.write(
                f"\n## {title}\n\n"
                f"    $ {command}\n{output}    Exit code: {result.returncode}\n"
            )
        if result.returncode not in accepted:
            return result.returncode or 1
        if title.startswith("6") and "Files skipped (0):" not in result.stdout:
            print("Bandit did not scan every file.", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
