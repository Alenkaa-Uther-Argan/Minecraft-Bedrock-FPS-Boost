# Changelog

## [1.8.0] - 2027-01-01

### Perbaikan Bug Kritis (Critical Fixes)
- **Fix Mob Invisible (Bogged, Stray, Warden):**
  - Mengganti nama `bogged.render_controllers.json` → `bogged_clothes.render_controllers.json` dan `stray.render_controllers.json` → `stray_clothes.render_controllers.json` agar tidak menimpa render controller body utama vanilla (`controller.render.bogged` & `controller.render.stray`).
  - Mengembalikan definisi `controller.render.warden` di `warden.render_controllers.json` agar tubuh utama Warden tetap terlihat normal sementara 5 layer bioluminescent/glow tetap disembunyikan.
- **Fix Freeze Flipbook Tidak Aktif:**
  - Memindahkan `flipbook_textures.json` dari root subpack ke path resmi Minecraft Bedrock `textures/flipbook_textures.json` di Level 3 & Level 4, serta menghapus `flipbook_textures.json` tidak lengkap di root pack.
  - Menambahkan `"frames": [0]` dan `"blend_frames": false` di seluruh 83 entri flipbook vanilla v1.26.70 agar tidak ada interpolasi frame maupun upload atlas berulang.
- **Fix `memory_tier` Lockout di HP Low-End:**
  - Mengembalikan `memory_tier` semua subpack dari `[1, 8, 12, 16]` menjadi `1` pada semua level agar perangkat RAM kecil (≤2 GB) tidak diblokir atau mendapat peringatan memori saat memilih Level 2, 3, atau 4.
- **Fix XP Orb Override Conflict:**
  - Mengganti `entity/xp_orb.entity.json` & `render_controllers/xp_orb.render_controllers.json` non-vanilla dengan `render_controllers/experience_orb.render_controllers.json` (`controller.render.experience_orb`) sesuai spesifikasi vanilla tanpa konflik Content Log.
- **Fix Wind Charge Shockwave Material:**
  - Mengubah material `wind_explosion.json` dan `breeze_wind_explosion.json` dari `particles_alpha` (alpha-test keras) ke `particles_blend` + `math.clamp(...)` agar cincin transparan dan animasi fade-out tampil mulus.
- **Fix UI Nineslice Mismatch:**
  - Menambahkan 8 file `.json` nineslice (`base_size: [16, 16]`) untuk `button_borderless_*` (6 varian) serta `cell_image` & `cell_image_invert` agar border tombol dan slot UI Smoked Charcoal tidak melar.
- **Fix Subtitle Audio Hilang:**
  - Mengembalikan field `subtitle` dan `load_on_low_memory: true` pada `sounds/sound_definitions.json`.

### Fitur Baru & Pembaruan Konten (Bedrock 1.21.50 – 26.x)
- **Ekspansi Partikel (77 → 169 Partikel Dinonaktifkan):**
  - Menambahkan partikel ledakan standar yang sebelumnya terlewat (`explosion_particle`, `explosion_manual`, `death_explosion_emitter`, `dragon_death_explosion_emitter`), `basic_crit_particle`, `warden_dig`, `breeze_ground_particle`, `redstone_wire_dust_particle`, `arrow_spell_emitter`, `mobflame`, seluruh 5 varian portal, efek status 1.21+ (`infested`, `oozing`, `weaving`, `wind_charged`, `raid_omen`, `trial_omen`, `freezing`), **falling leaves** (`biome_tinted_leaves`, Poplar), Pale Garden (`creaking_*`, `eyeblossom_*`), Firefly, dan partikel biome cave baru v1.26.70.
  - Menstandarkan seluruh file partikel ke format nol-overhead (`active_time: 0`, `num_particles: 0`) dan menyamakan nama file dengan Mojang `bedrock-samples`.
- **Fog Nether + Disable Volumetric Fog (Vibrant Visuals):**
  - Menambahkan dukungan fog untuk seluruh **5 biome Nether** (`hell`, `crimson_forest`, `warped_forest`, `basalt_deltas`, `soulsand_valley`).
  - Menonaktifkan **Volumetric Air Fog** (`max_density: 0.0`) di seluruh 43 biome terkait pada Level 3 & Level 4 untuk mengurangi beban shader Vibrant Visuals.
  - Menyelaraskan jarak fog Level 1–4 dan memperbaiki fog `ice_caves` yang sebelumnya terlalu pekat (`0.1`) pada Level 1 & 2.
- **Tekstur Baru v1.26.70 & Cleanup:**
  - Menambahkan Fast Leaves opaque untuk 3 varian daun baru **Poplar** (`orange`, `red`, `yellow`) dan tekstur ringan untuk **Trapped Chest** (`trapped.png`, `trapped_double.png`) di Level 3 & 4.
  - Menghapus duplikat `.png` yang tidak digunakan vanilla di folder daun/banner, serta menambahkan `paper_doll_padding` pada `hud_screen.json` Level 2–4.
- **Struktur Repository & Tooling:**
  - Merapikan seluruh file repository dari file datar di root menjadi struktur resource pack resmi, dilengkapi `scripts/validate_pack.py` dan `scripts/build_mcpack.py`.

---

## [1.7.0] - 2026-12-21
- Rilis `RRH_Boost_FPS_V1.7_Fixed.mcpack` (diunggah di tag `V1.6`): penonaktifan 77 partikel, no vignette/paper doll, fog biome, daun opaque, chest/banner ringan, no glint/awan, hide bat & potion cloud di Level 4.

## [1.3.0] - 2026-11-19
- Rilis awal `RRH.Boost.V1.3.mcpack` dengan 4 level subpack, UI Smoked Charcoal, Wind Charge Ring, dan indikator persentase retakan blok.
