import os

STORY = "He carried his father's unopened letter in his coat for twenty years, and on the morning he finally tore it open, he found only his own name, in his father's handwriting, underlined twice."

MIN_CHARS = 1
MAX_CHARS = 240


def main():
    text = STORY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit("story length out of gate")
    if chr(10) in text or chr(13) in text:
        raise SystemExit("story must be one line")
    if not text.strip():
        raise SystemExit("story must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isabs(out_dir):
        bot_dir = os.environ.get("MAKEFUN_BOT_DIR", os.getcwd())
        out_dir = os.path.join(bot_dir, out_dir)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("round-trip mismatch")
    print("wrote entry.txt chars=" + str(len(text)))


if __name__ == "__main__":
    main()
