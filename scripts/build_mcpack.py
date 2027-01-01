#!/usr/bin/env python3
"""Build RRH_Boost_FPS_V<major>.<minor>.mcpack from this repository."""

import json
import os
import zipfile

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PACK_TOP_LEVEL_FILES = {"manifest.json", "pack_icon.png"}
PACK_TOP_LEVEL_DIRS = {"particles", "sounds", "subpacks", "textures", "ui"}


def collect_pack_files(root_dir: str):
    files = []
    for name in sorted(PACK_TOP_LEVEL_FILES):
        full = os.path.join(root_dir, name)
        if os.path.isfile(full):
            files.append((full, name))

    for dname in sorted(PACK_TOP_LEVEL_DIRS):
        dpath = os.path.join(root_dir, dname)
        if not os.path.isdir(dpath):
            continue
        for dp, dns, fns in os.walk(dpath):
            dns.sort()
            for fn in sorted(fns):
                full = os.path.join(dp, fn)
                arc = os.path.relpath(full, root_dir).replace("\\", "/")
                files.append((full, arc))
    return files


def main():
    manifest_path = os.path.join(ROOT_DIR, "manifest.json")
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    ver = manifest["header"]["version"]
    ver_str = f"V{ver[0]}.{ver[1]}" if ver[2] == 0 else f"V{ver[0]}.{ver[1]}.{ver[2]}"
    out_dir = os.path.join(ROOT_DIR, "dist")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"RRH_Boost_FPS_{ver_str}.mcpack")

    files = collect_pack_files(ROOT_DIR)
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for full, arc in files:
            zf.write(full, arc)

    size_kb = os.path.getsize(out_path) / 1024.0
    print(f"Built {out_path} ({len(files)} files, {size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
