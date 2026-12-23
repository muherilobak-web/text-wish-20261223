import os

ENTRY = (
    "Dad, I can't delete your voicemail about picking up milk, "
    "because it's the last time I'll ever hear you say my name "
    "like I'm coming home."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
