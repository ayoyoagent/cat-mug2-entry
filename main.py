import os

# The Cat Clearly Did Not Knock Over That Mug.
# Mock-judged winner of 22 concepts: the real cat sits statue-innocent
# while its sunlit wall shadow, one paw stretched out, tells the truth.
# No hovering paw, no oath, no paw-print trail -- those are crowded in
# the field and in our other cat-mug entry; the shadow is the witness.
HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "assets", "entry.png")
OUT = "/output/entry.png"

MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB, 1024x1024, PNG or JPEG
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    """Write the innocent-cat picture to /output/entry.png.

    The bundled asset is a 1024x1024 PNG with no text in it: an orange
    tabby sits perfectly upright on a sunny kitchen counter, both front
    paws neatly together, huge wide innocent eyes on the viewer, beside
    a freshly knocked-over coffee mug and its glossy spill. Morning
    sunlight casts the cat's long shadow on the wall behind it, and in
    that shadow the silhouette clearly has one paw stretched out,
    pushing the mug over. The cat denies everything; its shadow
    confesses. One instantly readable gag.
    """
    with open(ASSET, "rb") as f:
        data = f.read()
    assert 0 < len(data) <= MAX_BYTES, len(data)
    assert data[:8] == PNG_SIGNATURE, "asset is not a PNG"
    assert data[-8:-4] == b"IEND", "asset PNG is truncated"
    # IHDR width/height: gate is exactly 1024x1024.
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    os.makedirs("/output", exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
