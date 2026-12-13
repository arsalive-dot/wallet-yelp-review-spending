"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

ENTRY = (
    "★★☆☆☆ Great location, terrible management: sat on all day, "
    "emptied at 1:47 a.m. for $38 novelty socks, billed monthly for a gym "
    "he last visited in January — then told ME to tighten my belt."
)


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
