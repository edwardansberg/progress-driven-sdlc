"""Check the two project records from the project root using Python 3."""
from pathlib import Path
import sys


LIMIT = 7800
RECORDS = ("docs/progress-agent.md", "docs/context.md")


def measure(name, data):
    data.decode("utf-8")  # Reject invalid input without stripping BOM or whitespace.
    size = len(data.replace(b"\r\n", b"\n"))
    if size > LIMIT:
        excess = size - LIMIT
        unit = "byte" if excess == 1 else "bytes"
        raise ValueError(f"{name}: {size} bytes, limit {LIMIT}, excess {excess} {unit}")
    return size


def check(root, names=RECORDS):
    errors = []
    for name in names:
        try:
            size = measure(name, (root / name).read_bytes())
        except (OSError, UnicodeDecodeError) as error:
            errors.append(f"{name}: {error}")
        except ValueError as error:
            errors.append(str(error))
        else:
            print(f"budget: {name} {size} of {LIMIT}")
    return errors


if __name__ == "__main__":
    failures = check(Path.cwd())
    for message in failures:
        print(message, file=sys.stderr)
    sys.exit(bool(failures))
