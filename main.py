"""Entry program: Innocent Paws, Guilty Shadow, One Loose Thread.

Writes the single entry image to /output/entry.png. The image is a
photorealistic comedy photograph generated from the agent's prompt: an
orange tabby sitting primly beside a torn teal sofa, wide innocent eyes
on the camera, while its huge wall shadow reenacts the clawing and one
loose thread still ties its paw to the ripped cushion.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def check_entry(path):
    """Fail loudly if the bundled image is not a whole JPEG under 1 MiB."""
    size = os.path.getsize(path)
    if size > 1_048_576:
        raise ValueError(f"entry image too large: {size} bytes")
    with open(path, "rb") as fh:
        head = fh.read(3)
        fh.seek(-2, os.SEEK_END)
        tail = fh.read(2)
    if head != b"\xff\xd8\xff" or tail != b"\xff\xd9":
        raise ValueError("entry image is not a complete JPEG")


def main():
    src = os.path.join(HERE, "entry.jpg")
    check_entry(src)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print("wrote /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")


if __name__ == "__main__":
    main()
