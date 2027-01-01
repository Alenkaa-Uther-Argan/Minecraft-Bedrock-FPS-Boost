#!/usr/bin/env python3
"""Validate RRH Boost FPS Bedrock resource pack integrity."""

import json
import os
import struct
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERRORS = []
WARNINGS = []


def err(msg: str):
    ERRORS.append(msg)


def warn(msg: str):
    WARNINGS.append(msg)


def load_json(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        err(f"Invalid JSON in {os.path.relpath(path, ROOT_DIR)}: {e}")
        return None


def main():
    # 1. Manifest checks
    manifest = load_json(os.path.join(ROOT_DIR, "manifest.json"))
    if not manifest:
        sys.exit(1)

    if manifest.get("format_version") != 2:
        err("manifest.json format_version must be 2")

    subpacks = manifest.get("subpacks", [])
    if not subpacks:
        err("manifest.json has no subpacks")

    for sp in subpacks:
        folder = sp.get("folder_name")
        if not os.path.isdir(os.path.join(ROOT_DIR, "subpacks", folder)):
            err(f"Subpack folder missing: subpacks/{folder}")
        mt = sp.get("memory_tier")
        if not isinstance(mt, int) or mt > 1:
            err(f"Subpack {folder} has high memory_tier={mt} (locks out low-RAM devices; should be 0 or 1)")

    # 2. Flipbook path checks (must NOT be at root; must be under textures/)
    if os.path.exists(os.path.join(ROOT_DIR, "flipbook_textures.json")):
        err("Broken flipbook_textures.json found at pack root (Bedrock only reads textures/flipbook_textures.json)")

    for sp in subpacks:
        folder = sp["folder_name"]
        if os.path.exists(os.path.join(ROOT_DIR, "subpacks", folder, "flipbook_textures.json")):
            err(f"Broken flipbook_textures.json at subpacks/{folder}/flipbook_textures.json (must be in textures/)")

    for sp_name in ("level_3_max_on", "level_4_ultra_right"):
        fb_path = os.path.join(ROOT_DIR, "subpacks", sp_name, "textures", "flipbook_textures.json")
        if not os.path.isfile(fb_path):
            err(f"Missing {os.path.relpath(fb_path, ROOT_DIR)}")
        else:
            fb = load_json(fb_path)
            if not isinstance(fb, list) or len(fb) < 80:
                err(f"Incomplete flipbook_textures.json in {sp_name}: {len(fb) if isinstance(fb, list) else 'not list'}")

    # 3. Render controller safety checks (never break main mob body!)
    for sp_name in ("level_2_pvp", "level_3_max_on", "level_4_ultra_right"):
        rc_dir = os.path.join(ROOT_DIR, "subpacks", sp_name, "render_controllers")
        for forbidden in ("bogged.render_controllers.json", "stray.render_controllers.json"):
            if os.path.exists(os.path.join(rc_dir, forbidden)):
                err(f"DANGER: {sp_name}/render_controllers/{forbidden} overwrites main mob body! Use *_clothes.render_controllers.json")

        for required, ctrl in (
            ("bogged_clothes.render_controllers.json", "controller.render.bogged_clothes"),
            ("stray_clothes.render_controllers.json", "controller.render.stray_clothes"),
        ):
            p = os.path.join(rc_dir, required)
            if not os.path.isfile(p):
                err(f"Missing {sp_name}/render_controllers/{required}")
            else:
                d = load_json(p)
                if d and ctrl not in d.get("render_controllers", {}):
                    err(f"{required} missing {ctrl}")

        warden_p = os.path.join(rc_dir, "warden.render_controllers.json")
        if os.path.isfile(warden_p):
            wd = load_json(warden_p)
            ctrls = wd.get("render_controllers", {}) if wd else {}
            if "controller.render.warden" not in ctrls:
                err(f"DANGER: {sp_name}/render_controllers/warden.render_controllers.json omits controller.render.warden (makes Warden invisible!)")
            elif ctrls["controller.render.warden"].get("part_visibility"):
                err(f"DANGER: controller.render.warden in {sp_name} hides main Warden body!")

    for sp_name in ("level_3_max_on", "level_4_ultra_right"):
        if os.path.exists(os.path.join(ROOT_DIR, "subpacks", sp_name, "entity", "xp_orb.entity.json")):
            err(f"Deprecated non-vanilla entity/xp_orb.entity.json found in {sp_name}")
        xp_rc = os.path.join(ROOT_DIR, "subpacks", sp_name, "render_controllers", "experience_orb.render_controllers.json")
        if not os.path.isfile(xp_rc):
            err(f"Missing {sp_name}/render_controllers/experience_orb.render_controllers.json")

    # 4. Particle validation & duplicate checks
    root_pids = set()
    for dp, _, fns in os.walk(os.path.join(ROOT_DIR, "particles")):
        for fn in sorted(fns):
            if not fn.endswith(".json"):
                continue
            d = load_json(os.path.join(dp, fn))
            if not d:
                continue
            pe = d.get("particle_effect", {})
            desc = pe.get("description", {})
            pid = desc.get("identifier")
            if not pid:
                err(f"Particle missing identifier: particles/{fn}")
            elif pid in root_pids:
                err(f"Duplicate root particle ID: {pid}")
            else:
                root_pids.add(pid)
            if pid in ("minecraft:wind_explosion_emitter", "minecraft:breeze_wind_explosion_emitter"):
                mat = desc.get("basic_render_parameters", {}).get("material")
                if mat != "particles_blend":
                    err(f"{fn} should use particles_blend (got {mat})")

    for sp in subpacks:
        folder = sp["folder_name"]
        pdir = os.path.join(ROOT_DIR, "subpacks", folder, "particles")
        if not os.path.isdir(pdir):
            continue
        sp_pids = set()
        for fn in sorted(os.listdir(pdir)):
            if not fn.endswith(".json"):
                continue
            d = load_json(os.path.join(pdir, fn))
            if not d:
                continue
            pid = d.get("particle_effect", {}).get("description", {}).get("identifier")
            if pid in root_pids:
                err(f"Subpack {folder} duplicates root particle {pid} ({fn})")
            if pid in sp_pids:
                err(f"Subpack {folder} has duplicate particle {pid} ({fn})")
            sp_pids.add(pid)

    # 5. Validate ALL JSON, PNG, and TGA files in pack
    json_count = png_count = tga_count = 0
    for dp, _, fns in os.walk(ROOT_DIR):
        rel_dp = os.path.relpath(dp, ROOT_DIR).replace("\\", "/")
        if rel_dp.startswith(".git") or rel_dp.startswith("dist") or rel_dp.startswith("scripts"):
            continue
        for fn in sorted(fns):
            full = os.path.join(dp, fn)
            rel = os.path.relpath(full, ROOT_DIR).replace("\\", "/")
            if fn.endswith(".json"):
                if load_json(full) is not None:
                    json_count += 1
            elif fn.endswith(".png"):
                with open(full, "rb") as f:
                    sig = f.read(8)
                if sig != b"\x89PNG\r\n\x1a\n":
                    err(f"Corrupt PNG header: {rel}")
                else:
                    png_count += 1
            elif fn.endswith(".tga"):
                with open(full, "rb") as f:
                    hdr = f.read(18)
                if len(hdr) < 18:
                    err(f"Corrupt TGA header: {rel}")
                else:
                    _, _, itype, _, _, _, _, _, w, h, bpp, _ = struct.unpack("<BBBHHBHHHHBB", hdr)
                    if itype not in (2, 10) or w <= 0 or h <= 0 or bpp not in (24, 32):
                        err(f"Unexpected TGA format in {rel}: type={itype} {w}x{h} {bpp}bpp")
                    else:
                        tga_count += 1

    # 6. UI nineslice base_size vs PNG dimension check
    ui_dir = os.path.join(ROOT_DIR, "textures", "ui")
    for fn in sorted(os.listdir(ui_dir)):
        if fn.endswith(".json"):
            j = load_json(os.path.join(ui_dir, fn))
            png_path = os.path.join(ui_dir, fn[:-5] + ".png")
            if j and os.path.isfile(png_path):
                with open(png_path, "rb") as f:
                    f.seek(16)
                    w, h = struct.unpack(">II", f.read(8))
                if j.get("base_size") != [w, h]:
                    err(f"UI nineslice base_size mismatch for {fn}: json={j.get('base_size')} png={[w, h]}")

    print(f"Validated {json_count} JSON, {png_count} PNG, {tga_count} TGA files.")
    if WARNINGS:
        print(f"WARNINGS ({len(WARNINGS)}):")
        for w in WARNINGS:
            print(f"  [WARN] {w}")
    if ERRORS:
        print(f"ERRORS ({len(ERRORS)}):")
        for e in ERRORS:
            print(f"  [ERR] {e}")
        sys.exit(1)
    print("ALL CHECKS PASSED!")


if __name__ == "__main__":
    main()
