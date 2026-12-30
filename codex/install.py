"""Install the Codex editions. Use --all for both animation workflows too."""
import argparse
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAMES = ("pixelbanana", "pixelbanana-anim", "pixelbanana-video-anim")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dest", type=Path, default=Path.home() / ".agents" / "skills")
    parser.add_argument("--all", action="store_true", help="include sprite and video animation")
    args = parser.parse_args()
    root = args.dest.expanduser().resolve()
    jobs = []
    for name in NAMES if args.all else NAMES[:1]:
        src = HERE.parent / name / "lab"
        doc = HERE / name / "SKILL.md"
        dest = root / name
        if not src.is_dir() or not doc.is_file():
            parser.error(f"Incomplete source for {name}")
        if dest.is_symlink() or dest.resolve() in (src.parent, doc.parent) or src in dest.resolve().parents:
            parser.error(f"Unsafe destination: {dest}")
        jobs.append((src, doc, dest))
    for src, doc, dest in jobs:
        shutil.copytree(src, dest / "lab", dirs_exist_ok=True,
                        ignore=shutil.ignore_patterns("Test", "__pycache__", "*.pyc"))
        shutil.copy2(doc, dest / "SKILL.md")
        print(f"installed: {dest}")


if __name__ == "__main__":
    main()
