<div align="center">

<h1>RRH Boost FPS</h1>

<img src="pack_icon.png" width="80" height="80" alt="RRH Boost FPS icon" />

**Resource pack FPS boost untuk Minecraft Bedrock Edition (1.20 – 26.x) yang dirancang untuk HP low-end hingga PvP kompetitif tanpa mengorbankan kejernihan gameplay.**

[![Latest Release](https://img.shields.io/github/v/release/Alenkaa-Uther-Argan/Minecraft-Bedrock-FPS-Boost?label=release&color=409566)](https://github.com/Alenkaa-Uther-Argan/Minecraft-Bedrock-FPS-Boost/releases/latest)
![Minecraft Bedrock 1.20–26.x](https://img.shields.io/badge/Bedrock-1.20%20%E2%80%93%2026.x-278557?logo=minecraft&logoColor=white)
![Subpacks 4 Levels](https://img.shields.io/badge/Subpacks-4%20Levels-512BD4)
[![CC BY-NC-SA 4.0](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-e56b24)](LICENSE)
<br />
[![Total Downloads](https://img.shields.io/github/downloads/Alenkaa-Uther-Argan/Minecraft-Bedrock-FPS-Boost/total?color=1675d1)](https://github.com/Alenkaa-Uther-Argan/Minecraft-Bedrock-FPS-Boost/releases)
[![Last Commit](https://img.shields.io/github/last-commit/Alenkaa-Uther-Argan/Minecraft-Bedrock-FPS-Boost/main?color=62b122)](https://github.com/Alenkaa-Uther-Argan/Minecraft-Bedrock-FPS-Boost/commits/main/)

[![Download MCPACK](https://img.shields.io/badge/Download-MCPACK%20(267%20KB)-238636?logo=minecraft&logoColor=white)](https://github.com/Alenkaa-Uther-Argan/Minecraft-Bedrock-FPS-Boost/releases/latest)
[![Changelog V1.8](https://img.shields.io/badge/Changelog-V1.8-0969da)](CHANGELOG.md)
[![4 Level Subpack](https://img.shields.io/badge/Subpacks-Lite%20%E2%86%92%20Ultra-6f42c1)](#4-pilihan-level-subpack)
[![Build & Validasi](https://img.shields.io/badge/Build-Python%203-00897b?logo=python&logoColor=white)](#build--validasi-dari-source)

[Fitur Utama](#fitur-utama) · [4 Level Subpack](#4-pilihan-level-subpack) · [Cara Pemasangan](#cara-pemasangan) · [Build & Validasi](#build--validasi-dari-source) · [Changelog](CHANGELOG.md) · [Lisensi](#lisensi)

</div>

> **Created by [@Alenkaa-Uther-Argan](https://github.com/Alenkaa-Uther-Argan) (Uther Altara)** — kompatibel dengan **Minecraft Bedrock 1.20 – 26.x (`v1.26.70`)** serta ramah perangkat low-RAM (`memory_tier: 1` di semua level).

---

## Fitur Utama

- **169 Partikel Vanilla Dinonaktifkan Bertahap (Update s/d v1.26.70):**
  - Menghapus partikel berat: pecahan blok, debu jatuh, asap, semua jenis ledakan (`explosion_particle`, `huge_explosion`, `large_explosion`, `death_explosion`, TNT, Creeper, End Crystal, Respawn Anchor), Mace smash, Warden dig, Breeze dust, redstone wire/ore/torch dust, serta **partikel daun gugur** (`biome_tinted_leaves`, Cherry, Pale Oak, Poplar) dan firefly/biome baru.
  - Menggunakan format emitter nol-overhead (`active_time: 0`, `num_particles: 0`) dan nama file yang 100% sesuai spesifikasi vanilla Bedrock.
- **Wind Charge Ring Minimalis (Alpha Blend Halus):**
  - Menampilkan cincin shockwave tipis berwarna cyan transparan dengan animasi fade-out halus (`particles_blend`) saat Wind Charge / Breeze meledak.
- **Indikator Persentase Retakan Blok (`10%` – `100%`):**
  - Memudahkan membaca progres menambang blok secara presisi tanpa tertutup partikel pecahan blok.
- **Custom Smoked Charcoal UI:**
  - Tampilan Inventory, Container, Button, dan Hotbar semi-transparan dengan aksen silver serta konfigurasi `nineslice` lengkap untuk semua tekstur UI.
- **No Vignette & No 3D Paper Doll:**
  - Menonaktifkan vignette gelap di tepi layar (Level 1+) dan menyembunyikan 3D Paper Doll + padding HUD (Level 2+).
- **Fog Optimization (Overworld, End, Nether + Vibrant Visuals):**
  - Mengatur jarak kabut secara bertahap di seluruh dimensi (termasuk **5 biome Nether**: Nether Wastes, Crimson Forest, Warped Forest, Basalt Deltas, Soul Sand Valley) dengan tetap mempertahankan kabut air, lava, dan transisi vanilla.
  - Menonaktifkan **Volumetric Air Fog** (`max_density: 0.0`) di 43 biome pada Level 3 & Level 4 untuk menghemat beban GPU pada mode **Vibrant Visuals**.
- **Freeze 83 Flipbook Textures (Level 3 & 4):**
  - Membekukan seluruh 83 tekstur animasi vanilla (air, lava, api, portal, sea lantern, kelp, seagrass, sculk, respawn anchor, copper lantern, firefly bush, dll.) melalui `textures/flipbook_textures.json` pada 1 frame statis tanpa frame blending.
- **Fast Leaves Opaque + Optimasi Entitas & Audio:**
  - Daun opaque untuk semua pohon termasuk **Pale Oak** dan **Poplar (Orange/Red/Yellow)**, chest & banner ringan, serta pengurangan volume dan jarak dengar suara XP orb & piston (tetap mendukung subtitle/closed captions).

---

## 4 Pilihan Level Subpack

Seluruh level menggunakan `memory_tier: 1` sehingga **semua perangkat (termasuk HP RAM 2 GB)** bebas memilih level mana pun tanpa peringatan memori.

| Level | Nama Subpack | Optimasi yang Aktif |
| :--- | :--- | :--- |
| **Level 1 (Kiri)** | **Lite** | UI Smoked Charcoal + Persentase Blok + No Vignette + 96 Partikel Berat & Daun OFF + Wind Charge Ring + Fog Ringan (Overworld/End/Nether) |
| **Level 2** | **PvP Clean** | Semua Level 1 + No 3D Paper Doll + Hide Overlay Bogged/Stray/Warden (body tetap terlihat) + Ultra-Low Fire + End Sky Bersih + 71 Partikel PvP/Api/Portal/Air/Efek OFF |
| **Level 3** | **Max FPS** | Semua Level 2 + Fog Dekat + **No Volumetric Fog (Vibrant Visuals)** + **Freeze 83 Flipbook** + Fast Leaves Opaque + Chest/Banner Ringan + No Glint/Awan + XP Orb Invisible |
| **Level 4 (Kanan)** | **Ultra FPS** | Semua Level 3 + Fog Ekstrem + Hide Bat + Hide Lingering Potion & Dragon Breath Cloud |

---

## Cara Pemasangan

1. Unduh file **`RRH_Boost_FPS_V1.8.mcpack`** pada halaman **Releases** (atau build sendiri dari source repo ini).
2. Buka/ketuk file `.mcpack` tersebut untuk mengimpornya otomatis ke Minecraft Bedrock.
3. Aktifkan melalui **Settings → Global Resources** (atau pengaturan Resource Pack di World), klik ikon gear (⚙), lalu geser slider subpack sesuai kebutuhan.

---

## Build & Validasi dari Source

Persyaratan: **Python 3** (tanpa library eksternal).

```bash
# Validasi seluruh JSON, render controller, flipbook, nineslice UI, dan tekstur
python scripts/validate_pack.py

# Build file .mcpack ke folder dist/
python scripts/build_mcpack.py
```

---

## Changelog

Lihat [CHANGELOG.md](CHANGELOG.md) untuk daftar lengkap perbaikan bug dan pembaruan di setiap versi.

---

## Lisensi

Proyek ini dilisensikan di bawah **[Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](LICENSE)**.

- **Attribution (BY):** Wajib mencantumkan kredit kepada **Uther Altara (Alenkaa-Uther-Argan)** beserta tautan ke repository ini.
- **NonCommercial (NC):** Tidak boleh digunakan untuk tujuan komersial (termasuk dijual ulang atau diunggah ke situs monetisasi tanpa izin).
- **ShareAlike (SA):** Jika Anda memodifikasi atau membuat turunan dari pack ini, hasilnya wajib didistribusikan dengan lisensi yang sama (**CC BY-NC-SA 4.0**).

