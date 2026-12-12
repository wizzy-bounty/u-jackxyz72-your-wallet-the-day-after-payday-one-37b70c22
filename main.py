import os

ENTRY = (
    "At 9:03 I was fat with wages; by 9:17 rent, the phone bill, "
    "and a flash-sale air fryer had split me like an inheritance."
)


OUTPUT_NAME = "entry.txt"


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_NAME), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
