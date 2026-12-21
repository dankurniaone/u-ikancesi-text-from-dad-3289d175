"""Text From Dad entry for make.fun.

Writes one dad reply (160 characters or fewer) to entry.txt.
Standard library only.
"""

import os

LINE = (
    "Ok. Been typing this since 6:04, one finger, glasses on my forehead. "
    "Your mother just typed three paragraphs about soup. "
    "Hers will land first. - Dad"
)


def candidate_dirs():
    """Yield output directories in priority order, without duplicates."""
    seen = []
    for path in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "./output"):
        if path and path not in seen:
            seen.append(path)
            yield path


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry is {len(text)} chars, limit is 160")

    last_error = None
    for out_dir in candidate_dirs():
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
        except OSError as error:  # e.g. /output not writable outside grader
            last_error = error
            continue
        print(f"wrote {len(text)} chars to {path}")
        return
    raise last_error


if __name__ == "__main__":
    main()
