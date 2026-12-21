"""Text from Dad one-liner entry builder."""

import os

LINE = "Garage door was open 2 hours. A raccoon looked in twice. If he moves in, he's your brother now and he gets your parking spot."
assert len(LINE) <= 160


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(".", "output"))

    for directory in targets:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
