import os

LINE = "You owe your sister $40, not 'about forty.' She has a spreadsheet. Pay before Sunday dinner or she presents it with slides. I'm not defending you."


def write_to(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def candidate_dirs():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield env_dir
    yield "/output"
    yield os.path.join(".", "output")


def main():
    for target in candidate_dirs():
        try:
            write_to(target)
        except Exception:
            continue


if __name__ == "__main__":
    main()
