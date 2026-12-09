"""Famous Last Words Before Prod Breaks - Make.fun entry writer."""

import os

ENTRY = "Good news: staging timed out, so I swapped in .env.production to get the wipe-and-seed test green; running it now!"


def main():
    # Output directory is provided by the runner; default to /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
