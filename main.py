import os
from pathlib import Path

ENTRY_LINE: str = (
    'The Factory Resets — hit song: "Please Accept the Terms of Service to Hear the Bass Drop"'
)


def main() -> None:
    # Print exactly one funny line to stdout
    print(ENTRY_LINE)

    # Write line to local output/entry.txt
    local_path = Path("output/entry.txt")
    local_path.parent.mkdir(parents=True, exist_ok=True)
    local_path.write_text(f"{ENTRY_LINE}\n", encoding="utf-8")

    # Write line to container / environment output path if accessible
    env_target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    target_path = Path(env_target)
    if (
        target_path.is_dir()
        or env_target.endswith(("/", "\\"))
        or (not target_path.suffix and target_path.name != "entry.txt")
    ):
        target_path = target_path / "entry.txt"
    try:
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    except Exception:
        pass


if __name__ == "__main__":
    main()
