#!/usr/bin/env python3
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from zipfile import ZipFile

repo_dir = Path("pinoymoviepedia")
apk_dir = repo_dir / "apk"
icon_dir = repo_dir / "icon"
apk_dir.mkdir(parents=True, exist_ok=True)
icon_dir.mkdir(parents=True, exist_ok=True)

apk_candidates = list(Path("src/en/pinoymoviepedia/build/outputs/apk/release").glob("*.apk"))
if len(apk_candidates) != 1:
    raise SystemExit(f"Expected exactly one release APK, found {len(apk_candidates)}")
apk = apk_candidates[0]

sdk = Path(os.environ["ANDROID_HOME"])
build_tools = sorted((sdk / "build-tools").glob("*"), reverse=True)
if not build_tools:
    raise SystemExit("Android build-tools not found")
aapt = build_tools[0] / "aapt"
badging = subprocess.check_output([str(aapt), "dump", "--include-meta-data", "badging", str(apk)], text=True)

def capture(pattern, text=badging, flags=0):
    m = re.search(pattern, text, flags)
    if not m:
        raise SystemExit(f"Could not read APK metadata matching {pattern!r}")
    return m.group(1)

package = capture(r"package: name='([^']+)'")
version_code = int(capture(r"versionCode='([^']+)'"))
version_name = capture(r"versionName='([^']+)'")
label = capture(r"^application-label:'([^']+)'", flags=re.M)
icon_path = capture(r"^application-icon-320:'([^']+)'", flags=re.M)
nsfw = int(capture(r"'tachiyomi\.animeextension\.nsfw' value='([^']+)'"))

with ZipFile(apk) as zf:
    icon_bytes = zf.read(icon_path)
(icon_dir / f"{package}.png").write_bytes(icon_bytes)

# Inspector supplies the canonical source name, language, ID and base URL.
inspector = json.loads(Path("inspector-output.json").read_text(encoding="utf-8"))
sources = inspector.get(package)
if not sources:
    raise SystemExit(f"Inspector did not report source metadata for {package}")

apk_name = f"aniyomi-en.pinoymoviepedia-v{version_name}.apk"
target_apk = apk_dir / apk_name
shutil.copy2(apk, target_apk)
for old_apk in apk_dir.glob("aniyomi-en.pinoymoviepedia-v*.apk"):
    if old_apk != target_apk:
        old_apk.unlink()

fingerprint = os.environ["REPO_SIGNING_FINGERPRINT"].lower().replace(":", "")
base = os.environ["GITHUB_REPOSITORY"]
branch = os.environ["GITHUB_REF_NAME"]
raw_root = f"https://raw.githubusercontent.com/{base}/{branch}/pinoymoviepedia"
source_list = []
legacy_sources = []
for s in sources:
    source_list.append({
        "id": int(s["id"]),
        "name": s["name"],
        "language": s["lang"],
        "homeUrl": s["baseUrl"],
        "mirrorUrls": [],
        "message": None,
    })
    legacy_sources.append({
        "name": s["name"],
        "lang": s["lang"],
        "id": str(s["id"]),
        "baseUrl": s["baseUrl"],
    })

entry = {
    "name": label.replace("Aniyomi: ", ""),
    "packageName": package,
    "resources": {
        "apkUrl": f"{raw_root}/apk/{apk_name}",
        "iconUrl": f"{raw_root}/icon/{package}.png",
    },
    "extensionLib": version_name.split(".", 1)[0],
    "versionCode": version_code,
    "versionName": version_name,
    "contentWarning": "NSFW" if nsfw else "SAFE",
    "isTorrent": False,
    "sources": source_list,
}
v2 = {
    "name": "PinoyMoviePedia Repository",
    "badgeLabel": "PMP",
    "signingKey": fingerprint,
    "contact": {"website": f"https://github.com/{base}"},
    "iconUrl": None,
    "extensionList": {"extensions": [entry]},
}
(repo_dir / "index.v2.json").write_text(json.dumps(v2, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
legacy = [{
    "name": label,
    "pkg": package,
    "apk": apk_name,
    "lang": "en",
    "code": version_code,
    "version": version_name,
    "nsfw": nsfw,
    "torrent": 0,
    "sources": legacy_sources,
}]
(repo_dir / "index.min.json").write_text(json.dumps(legacy, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"Indexed {package} {version_name}")
