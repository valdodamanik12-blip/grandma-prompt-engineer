import os

LINE = (
    "Grandma, I'm a prompt engineer: I ask a robot the same question more "
    "politely until it finally answers, like Grandpa pretending he wasn't lost."
)


def main() -> None:
    assert len(LINE) <= 200 and len(LINE.split()) <= 25
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
