"""Install both project-local integrations on macOS. Never replace user files."""
from pathlib import Path
import os
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
HOME = Path.home()
DEST = HOME / "AI-Staff"
MARK = ".ai-staff-install"
TOKEN = "AI Staff project v3\n"


def expand(name):
    match = re.search(r"{([^}]+)}", name)
    if not match:
        return [name]
    return [name.replace(match[0], item) for item in match[1].split(",")]


def populate(stage):
    for line in (ROOT / "INSTALL.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith(("| 共通 |", "| Claude |", "| Codex |")):
            continue
        _, source, target = map(str.strip, line.strip("|").split("|"))
        sources, targets = expand(source), expand(target)
        if len(sources) != len(targets):
            raise ValueError(line)
        for src, dst in zip(sources, targets):
            path = stage / dst
            if stage not in path.resolve().parents or path.exists():
                raise ValueError(dst)
            if src == "空フォルダ":
                path.mkdir()
                continue
            original = ROOT / src
            if ROOT not in original.resolve().parents:
                raise ValueError(src)
            path.parent.mkdir(parents=True, exist_ok=True)
            if src.endswith("/"):
                if not original.is_dir() or original.is_symlink() or any(
                    f.is_symlink() for f in original.rglob("*")
                ):
                    raise ValueError(src)
                shutil.copytree(original, path)
                for f in original.rglob("*"):
                    if f.is_file() and f.read_bytes() != (path / f.relative_to(original)).read_bytes():
                        raise IOError(f)
                continue
            shutil.copyfile(original, path)
            if path.read_bytes() != original.read_bytes():
                raise IOError(dst)
    (stage / MARK).write_text(TOKEN, encoding="utf-8")


def main():
    if sys.argv[1:] not in ([], ["--remove"]):
        sys.exit("python3 install.py [--remove]")
    os.umask(0o077)
    marker = DEST / MARK
    if DEST.is_symlink() or marker.is_symlink():
        sys.exit("リンクのため変更しません")
    if DEST.exists():
        if not marker.is_file() or marker.read_text(encoding="utf-8") != TOKEN:
            sys.exit("既存の AI-Staff は変更しません。別の場所へ移してからお試しください")
        if sys.argv[1:]:
            backup = Path(tempfile.mkdtemp(prefix="AI-Staff-backup-", dir=HOME)) / DEST.name
            DEST.rename(backup)
            print("解除しました。会社の設定と記録を含む控え", backup)
        else:
            print("導入済みです。既存の内容はそのままです", DEST)
        return
    if sys.argv[1:]:
        print("解除済みです")
        return
    with tempfile.TemporaryDirectory(dir=HOME) as tmp:
        stage = Path(tmp) / DEST.name
        stage.mkdir()
        populate(stage)
        if DEST.exists() or DEST.is_symlink():
            sys.exit("導入先が使用中です")
        stage.rename(DEST)
    print("Claude Code と Codex でこのフォルダを開いてください", DEST)


if __name__ == "__main__":
    main()
