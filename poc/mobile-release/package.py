#!/usr/bin/env python3
"""Build a deterministic MPK ZIP and a SHA-256 sidecar."""
import hashlib
import json
import pathlib
import sys
import zipfile

root = pathlib.Path(__file__).resolve().parent
target = sys.argv[2] if len(sys.argv) > 2 else 'game'
app_id = {'home':'lb.home', 'game':'poc.tap-counter', 'clock':'lb.clock'}[target]
game = root / target
out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "dist")
out.mkdir(parents=True, exist_ok=True)
manifest_path = game / "manifest.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

if manifest['id'] != app_id:
    sys.exit('App ID mismatch')

payload_files = sorted(p for p in game.rglob("*") if p.is_file() and p.name != "manifest.json")
file_hashes = {
    p.relative_to(game).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
    for p in payload_files
}
manifest["files"] = file_hashes
manifest["packageFormat"] = "mpk-zip-v1"
manifest_path_out = out / "manifest.json"
manifest_path_out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

package = out / f'{manifest["id"]}-{manifest["version"]}.mpk'
with zipfile.ZipFile(package, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
    zf.writestr("manifest.json", manifest_path_out.read_bytes())
    for path in payload_files:
        zf.write(path, path.relative_to(game).as_posix())

digest = hashlib.sha256(package.read_bytes()).hexdigest()
(package.with_suffix(package.suffix + ".sha256")).write_text(f"{digest}  {package.name}\n", encoding="utf-8")
print(json.dumps({
    "package": str(package),
    "size": package.stat().st_size,
    "sha256": digest,
    "appId": manifest["id"],
    "version": manifest["version"]
}, ensure_ascii=False))
