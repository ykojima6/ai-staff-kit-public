"""Pinned SessionStart hook and explicit, signed common-file updater (macOS)."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import urllib.request

ROOT = Path(__file__).absolute().parents[1]
URL = "https://raw.githubusercontent.com/ykojima6/ai-staff-kit-public/main/release.json"
KEY_HASH = "652f7569b1e5093b6b2a705d1c101ab5118e90c6c57c59a30c697db41fa766d9"
# Build input for the packager only. Installed clients use signed manifests.
SKILLS = "approval-form company-book explain-flow fictional-photo finish-check flyer-campaign flyer-recruit hearing-sheet logo-check lp-service minutes-to-tasks prevent-repeat proof-count proposal-slides quote-invoice record reply-email review-skills ringi setup slides-comparison sns-vertical-video team-support terms-review update".split()
FILES = ["evals/baseline.json"] + ["skills/" + s + "/SKILL.md" for s in SKILLS]
for product, ext in (("codex", ".toml"), ("claude", ".md")):
    FILES.extend("agents/" + product + "/" + role + ext for role in ('staff-checker', 'staff-design', 'staff-diagram', 'staff-office', 'staff-proposal', 'staff-researcher', 'staff-social', 'staff-web'))
LIMIT = 512 * 1024


def local(name):
    path = ROOT
    for part in Path(name).parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("link")
    return path


def allowed_source(name):
    # Only data files, never a command, configuration, executable or arbitrary path.
    slug = r"[a-z0-9][a-z0-9-]{0,62}"
    if name == "evals/baseline.json":
        return True
    if re.fullmatch(rf"agents/(claude/staff-{slug}\.md|codex/staff-{slug}\.toml)", name):
        return True
    return bool(re.fullmatch(rf"skills/{slug}/(SKILL\.md|references/{slug}\.md)", name))


def targets(sources):
    apps = [p for p in ("codex", "claude") if local("." + p + "/agents").is_dir()]
    if not apps:
        raise ValueError("導入先不明")
    yield "evals/baseline.json", "evals/baseline.json"
    for app in apps:
        for src in sorted(sources):
            if src.startswith("skills/"):
                yield src, (".agents/" if app == "codex" else ".claude/") + src
            elif src.startswith("agents/" + app + "/"):
                yield src, "." + app + "/agents/" + Path(src).name


def canonical(payload):
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def verified(raw):
    if len(raw) > LIMIT:
        raise ValueError("size")
    key = local("evals/release.pub").read_bytes()
    if hashlib.sha256(key).hexdigest() != KEY_HASH:
        raise ValueError("key")
    bundle = json.loads(raw)
    data = bundle["payload"]
    with tempfile.TemporaryDirectory(dir=local("evals")) as tmp:
        allowed = Path(tmp) / "allowed"
        allowed.write_bytes(b"release " + key)
        sig = Path(tmp) / "sig"
        sig.write_bytes(bundle["signature"].encode("ascii"))
        subprocess.run(["/usr/bin/ssh-keygen", "-Y", "verify", "-I", "release",
                        "-f", str(allowed), "-n", "ai-staff-kit", "-s", str(sig)],
                       input=canonical(data), capture_output=True, timeout=2, check=True)
    if (type(data["version"]) is not int or data["version"] < 1
            or not re.fullmatch(r"[^\x00-\x1f\x7f]{1,100}", data["summary"])
            or not isinstance(data["files"], dict)
            or "evals/baseline.json" not in data["files"]
            or "skills/update/SKILL.md" not in data["files"]
            or not all(allowed_source(n) for n in data["files"])
            or not all(isinstance(x, str) for x in data["files"].values())):
        raise ValueError("format")
    return data


def fetch():
    with urllib.request.urlopen(URL, timeout=2) as stream:
        return stream.read(LIMIT + 1)


def current():
    raw = local("release.json").read_bytes()
    data = verified(raw)
    if local("KIT_VERSION.txt").read_bytes() != version(data):
        raise ValueError("version")
    return raw, data


def version(data):
    return (str(data["version"]) + "\n").encode()


def first(name):
    state = local("evals/.notified")
    state.mkdir(mode=0o700, exist_ok=True)
    try:
        with (state / name).open("x"):
            return True
    except FileExistsError:
        return False


def notice(product, event):
    if (event.get("hook_event_name") != "SessionStart" or event.get("agent_id")
            or event.get("source") not in ("startup", "resume")):
        return
    messages = []
    try:
        _, old = current()
        # Online checks are opt-in. A local release fixture needs no network.
        if URL.startswith("file:") or local("evals/release-notices.enabled").is_file():
            new = verified(fetch())
        else:
            new = old
        if new["version"] > old["version"] and first("release-" + str(new["version"])):
            messages.append("新しい版があります（" + new["summary"] + "）。入れる時は「AI社員を最新にして」と言ってください")
    except Exception:
        pass  # Offline or unverifiable. Keep the independent local model check.
    model = event.get("model")
    if isinstance(model, str) and model.strip():
        try:
            base = json.loads(local("evals/baseline.json").read_bytes())[product]["model"]
            if base and base != model and first(product + "-" + hashlib.sha256(model.encode()).hexdigest()):
                messages.append("新しいモデルです。AI社員の見直しを勧めます")
        except Exception:
            pass
    if messages:
        print(json.dumps({"systemMessage": "\n".join(messages)}, ensure_ascii=False))


def matches(path, expected):
    if expected is None:
        return not path.exists() and not path.is_symlink()
    return (path.is_file() and not path.is_symlink() and path.stat().st_nlink == 1
            and path.read_bytes() == expected)


def replace(name, before, after):
    dest = local(name)
    if not matches(dest, before):
        raise ValueError("concurrent edit")
    if after is None:
        dest.unlink()  # The old, signed copy is already in the backup.
        return
    if before is None:
        dest.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(after)
            if before is not None:
                os.fchmod(f.fileno(), dest.stat().st_mode & 0o777)
            f.flush()
            os.fsync(f.fileno())
            if local(name) != dest or not matches(dest, before):
                raise ValueError("concurrent edit")
            if before is None:
                os.link(tmp, dest)  # Exclusive creation, even if a name appeared.
            else:
                os.replace(tmp, dest)
        finally:
            tmp.unlink(missing_ok=True)


def payload_bytes(bundle, src):
    text = bundle["files"].get(src)
    return None if text is None else text.encode("utf-8")


def save_list(path, entries):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        f.write(canonical(sorted(entries)))
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, path)


def change(back=False):
    state = local(".kit-history")
    state.mkdir(mode=0o700, exist_ok=True)
    with local(".kit-history/lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        raw, old = current()
        previous = local(".kit-history/" + str(old["version"]) + ".json")
        if back and not previous.is_file():
            print("戻せる版がありません")
            return
        incoming = previous.read_bytes() if back else fetch()
        new = verified(incoming)
        if back and new["version"] >= old["version"]:
            raise ValueError("rollback")
        if not back and new["version"] <= old["version"]:
            print("新しい版はありません")
            return
        # Membership matters: an earlier custom edit can happen to equal the
        # incoming version. It was never installed by us and must stay on rollback.
        receipt = local(".kit-history/" + str((old if back else new)["version"]) + ".files")
        installed = json.loads(receipt.read_bytes()) if back else None
        if back and not isinstance(installed, list):
            raise ValueError("history")
        # A pre-existing file can equal a later release byte-for-byte.
        # Remember collisions through further upgrades and rollbacks.
        kept = local(".kit-history/" + str(old["version"]) + ".kept")
        protected = set(json.loads(kept.read_bytes())) if kept.exists() else set()
        next_kept = local(".kit-history/" + str(new["version"]) + ".kept")
        changes, skips = [], []
        for src, dst in targets(old["files"].keys() | new["files"].keys()):
            path = local(dst)
            before, after = payload_bytes(old, src), payload_bytes(new, src)
            if (dst in protected or not matches(path, before)
                    or (back and before != after and dst not in installed)):
                skips.append(dst)
            elif before != after:
                changes.append((dst, before, after))
        if not back:
            backup = local(".kit-history/" + str(new["version"]) + ".json")
            if not backup.exists():
                with backup.open("xb") as f:
                    f.write(raw)
                    f.flush()
                    os.fsync(f.fileno())
            if backup.read_bytes() != raw:
                raise ValueError("backup conflict")
            save_list(receipt, [dst for dst, _, _ in changes])
        save_list(next_kept, skips)
        changes += [("release.json", raw, incoming), ("KIT_VERSION.txt", version(old), version(new))]
        done = []
        try:
            for name, before, after in changes:
                replace(name, before, after)
                done.append((name, after, before))
                if not matches(local(name), after):
                    raise IOError("readback")
            current()
        except BaseException:
            for entry in reversed(done):
                replace(*entry)
            raise
        print("版", new["version"], "に戻しました" if back else "に更新しました")
        if skips:
            print("変更せず保持", *skips)
        if not back:
            print("戻す時は「AI社員を前の版に戻して」と言ってください")


if __name__ == "__main__":
    if sys.argv[1:] in (["codex"], ["claude"]):
        try:
            notice(sys.argv[1], json.load(sys.stdin))
        except Exception:
            pass
    elif sys.argv[1:] in (["update"], ["rollback"]):
        try:
            change(sys.argv[1] == "rollback")
        except Exception:
            sys.exit("中身が確認できないので入れません")
    else:
        sys.exit("update / rollback")
