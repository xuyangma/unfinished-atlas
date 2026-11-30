"""Install Unfinished Atlas in the specified project's local Codex skill directory."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import copytree

if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    project = parser.parse_args().project.resolve(strict=True)
    if not project.is_dir():
        parser.error("Choose an existing project directory")
    dest = project / ".agents" / "skills" / "unfinished-atlas"
    if any(entry.is_symlink() for entry in (dest, dest.parent, dest.parent.parent)):
        parser.error("Installation path contains a symbolic link")
    if dest.exists():
        parser.error("A Unfinished Atlas directory already exists")
    copytree(Path(__file__).resolve().parent / "skills" / "unfinished-atlas", dest)
    print("Installed .agents/skills/unfinished-atlas")
