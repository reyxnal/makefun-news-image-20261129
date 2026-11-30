"""Write this entry's image to the output directory.

The repository holds the finished PNG next to this file. The program
copies those exact bytes to entry.png in the output directory, using
only the Python standard library, so both grader runs produce the
same file.
"""

import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def source_image():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_image():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.png")


def read_entry(path):
    with open(path, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry image is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("entry image is over 1 MiB")
    return data


def main():
    data = read_entry(source_image())
    dst = output_image()
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
