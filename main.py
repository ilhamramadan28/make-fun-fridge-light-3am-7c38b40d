import os

LINE = (
    "I saw you eat your sister's labelled tiramisu, whispering "
    "'just levelling it' — at breakfast the cat gets blamed, again, "
    "for a crime requiring thumbs."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
