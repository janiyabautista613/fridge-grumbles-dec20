import os

ENTRY = (
    "2 AM. You told the cat you're eating clean, yet here you are again "
    "in my light, eating shredded cheese by the handful like a raccoon."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
