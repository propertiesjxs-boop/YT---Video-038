# JxS Realty — YouTube Editing Style Guide (Surya)

Digabung dari 4 video referensi: **033, 034, 035, 036** ("Final Draft"). Angka pasti ada di `style-tokens.json`.

**Tanda kepastian**
- **[Terukur]** = diukur dari file/frame
- **[Terlihat]** = diamati dari frame (angka perkiraan)
- **[Standar]** = keputusan baku untuk video baru, dipilih karena referensi tidak seragam → **disetujui (21 Des 2026)**
- **[Belum pasti]** = tidak bisa dinilai dari data yang ada; jangan dijadikan aturan

Aturan emas: **satu hal dominan per layar**, selalu ada Surya (wajah atau lingkaran), warna hanya dari palet, setiap angka punya sumber.

---

## 1. Spesifikasi teknis
| Item | Referensi [Terukur] | Standar |
|---|---|---|
| Resolusi | 1920×1080 (semua) | 1920×1080 |
| FPS | 25 (033, 035, 036) · 30 (034) | **25 fps** [Standar] |
| Audio | AAC 48 kHz stereo | sama |
| Loudness | 033: −16.0 · 036: −16.0 · 035: −14.4 · 034: −14.3 LUFS | **−16 LUFS integrated** [Standar] |
| True peak | −1.1 s/d −1.8 dBFS | ≤ −1 dBFS |
| Durasi | 14:43 · 13:17 · 10:57 · 10:48 | 10–15 menit |

## 2. Palet warna [Terukur dari piksel]
| Peran | Hex |
|---|---|
| Navy teks/judul | `#1B263A` |
| Navy kartu brand/logo | `#0F203C` |
| Emas aksen | `#C09A2B` (kisaran `#C09A2B–#CE9F29`) |
| Latar slide | `#ECF0F3` (035) – `#F5F6F8` (034), gradasi halus |
| Highlighter kutipan | `#FBE34B` |
| Putih | kartu, caption, teks di atas footage |
| Hijau ✓ / merah ✗ | hanya untuk makna (baik/buruk, sorotan), bukan dekorasi |
Chart: navy dan biru-abu untuk data, emas untuk nilai tak pasti, hijau untuk perbandingan "baru", merah untuk sorotan/peringatan.

## 3. Tipografi
- **Font utama**: sans geometris yang tampak seperti **Poppins** (SemiBold–ExtraBold untuk judul, Light/Regular untuk isi) [Terlihat; nama pasti belum dikonfirmasi].
- **Hierarki 3 level**: eyebrow (huruf kapital emas, letter-spacing lebar, ±20–24 px) → judul (navy bold, ±55–60 px) → isi (±40 px, angka kunci bold).
- **Kata kunci/angka di judul = emas** ("553 homes, **3 towers**").
- **Italic serif emas** (*freehold*, *is for you*, *of 2027*): kata penekan di area bawah-tengah footage di atas caption (033, 036).
- **Serif** hanya di kartu kutipan sumber (artikel berita).
- Section card: pil hitam "PART 2" (teks emas) + headline hitam sangat tebal, tengah layar, latar terang (035).

## 4. Layout: 8 mode layar
1. **Talking head penuh** — Surya tengah, latar putih keabuan, monstera kiri, meja kayu kanan-bawah.
2. **Slide materi + lingkaran Surya** — latar terang, 3 garis emas tipis diagonal di kanan-atas, judul kiri-atas, materi kiri-tengah, lingkaran kanan.
3. **Slide penuh tanpa lingkaran** — chart lebar, tabel, dan CTA (036).
4. **Kartu overlay di atas footage** — kartu putih bersudut membulat, garis emas di tepi atas, pojok kanan-atas (x ≈1145–1815, y ≈170–490); eyebrow emas + judul navy + daftar ✓ hijau / ✗ merah ("Not for you if…", "What big land buys you").
5. **Chip ikon** — 2–5 kartu putih kecil bertumpuk di kiri-atas (ikon + label 2 baris) untuk daftar fasilitas (034).
6. **Teks kinetic di sisi kosong** — lihat bagian 6.
7. **Pil/lower-third** — navy + teks putih ("TARGET PREVIEW: Q1 2027" + sub-teks "Subject to developer · TBC"), di atas caption atau di kiri/kanan atas; **tag topik tetap** di kiri-atas selama satu bagian ("PART 1 · WHY FREEHOLD…", 036).
8. **Kartu brand navy** — lihat bagian 8.
Elemen pendukung yang muncul di beberapa video: kartu agenda "IN THIS VIDEO 01/02/03" (033), mock chat WhatsApp (033), diagram rute dengan titik emas (033), mockup buku "Free guide" (034/035), kartu 3 langkah (036), latar footage di-blur untuk peringatan "Remember this" (033).

Aturan penempatan: overlay di sisi kosong Surya; jangan menutup wajah; hindari tangan Surya melintasi kartu (terjadi di 035, sebaiknya dihindari).

## 5. Lingkaran Surya [Terukur di 035 dan 034]
| | 035 | 034 | Standar |
|---|---|---|---|
| Pusat | (1590, 560) | (1630, 545) | **(1600, 555)** |
| Diameter | ≈610 px (32%) | ≈525 px (27%) | **≈600 px (≈31%)** |
| Border | putih ≈8 px | putih ≈10 px | putih ≈9 px + bayangan lembut |
- Di 033 dan 036 terlihat serupa tetapi belum diukur [Belum pasti].
- Wajah diframe ketat (kepala + bahu); teks "Source:" kecil di bawah lingkaran, sejajar kiri dengan tepinya.
- Materi dibatasi zona kiri ≈ x80–1300 agar tidak menyentuh lingkaran.

## 6. Teks kinetic di atas footage
Dua gaya yang dipakai bersamaan, **keduanya dipertahankan**:
- **Punch/hook**: HURUF KAPITAL putih ExtraBold, ±100 px, kata kunci emas, di tengah-atas atau sisi atas, gradasi gelap tipis di belakang ("CONDO #8", "ONLY 2 NEW CONDOS", "QUICK FLIP? NOT FOR YOU").
- **Label konteks**: baris kecil putih tipis + baris besar putih/emas, rata kiri atau kanan di sisi kosong, ±50–60 px ("Upgrading from an HDB / in the **north?**").
Aturan: kata kunci emas; maksimal 2 baris; muncul tepat saat kata diucapkan.

## 7. Caption
- Putih, bold sans (Poppins SemiBold), 1 baris, tengah, baseline ≈ y1003–1005, outline/bayangan gelap tipis.
- Ukuran: 035 ≈ 44 px · 034 ≈ 34–36 px → **Standar: 44 px** [Standar]; ukuran di 033/036 belum diukur.
- 3–7 kata per baris, sentence case, mengikuti jeda ucapan; posisi sama di talking head dan slide.
- **[Belum pasti]**: animasi per kata / highlight kata.

## 8. Logo & logo sound [Terukur dari file asli + dicocokkan ke video]
**File resmi** (folder `assets/logo/`): `JxS_Logo_Intro_16x9.mp4` (6.5 s, 1920×1080, 60 fps, tanpa audio) dan `JxS Logo Sound.wav` (2.37 s).
- **Animasi logo** [Terlihat]: ±0.3–0.5 s garis emas diagonal muncul dengan kilatan → huruf **JXS** (putih-keabuan, garis emas menembus X) muncul → **"REALTY"** (putih, letter-spacing lebar) tampil huruf demi huruf (±1.5 s) → tahan → kilatan emas → fade ke latar navy (±5.5–6.5 s). Latar navy gradasi dengan cahaya lembut di tengah.
- **Logo sound** [Terukur]: dicocokkan dengan audio keempat video. Cocok **persis** (skor 1.00) di 033 (37.5 s & 879.6 s) dan 034 (37.2 s & 794.3 s); hampir persis di 036 (0.95–0.96, di 35.3 s & 638.1 s); di 035 cocok sebagian (0.50–0.58, di 34.7 s & 654.4 s — kemungkinan beda level/mix). Kesimpulan: **satu file sting yang sama** dipakai di semua video, mulai **bersamaan dengan awal kartu logo**.
- **Pemakaian di video**: kartu logo tengah (≈2.3–3 s) di ±35–38 detik dan kartu logo akhir. Durasi kartu akhir tidak seragam: 033 ≈3 s, 034 ≈3 s, 035 ≈2.4 s, 036 ≈10 s. **Standar [disetujui bersama nilai lain]**: tengah **3 s**, akhir **6.5 s** (animasi penuh) atau 3 s bila video sudah panjang.
- **Siap pakai**: `JxS_Logo_Card_Mid_3s.mp4` dan `JxS_Logo_Card_End_6.5s.mp4` (25 fps, sting sudah sinkron dari frame 0), plus `JxS_Logo_Still_1920x1080.png`.
- Ucapan dijeda selama kartu; sting tidak ditumpuk SFX lain.

## 9. Ritme, struktur & cut
- **Perubahan layar besar [Terukur]**: 033: 18 dalam 14:43 · 034: 32 dalam 13:17 · 035: 17 dalam 10:57 · 036: 12 dalam 10:48 → ganti mode layar tiap ±25–55 detik. Elemen grafis kecil muncul hampir tiap 10 detik.
- **Alur**: klaim → bukti (screenshot/chart/kartu) → kembali ke Surya.
- **Cold open** langsung ke hook, tanpa intro panjang; ada dua variasi: footage udara + judul (035), kartu teks vinyet "But this is the part / **nobody** is" (034).
- **Struktur**: kartu agenda di awal (033), section card "PART n" (035, 036), kartu brand navy sebagai jeda ±detik 35–40.
- **Penutup**: CTA ("WHATSAPP ME" pil emas atau "PINNED COMMENT → WHATSAPP"), tombol subscribe (merah → abu "SUBSCRIBED" di 034; pil navy di 035), tag nama "SURYA · JxS REALTY" (034), lalu kartu logo.
- **[Belum pasti]**: jump cut/zoom di dalam talking head, tipe dan durasi transisi.

## 10. Sorotan di materi sumber
- **Chart, tabel, screenshot** → **kotak outline merah** (034, 035, 036).
- **Kutipan teks artikel** → **highlighter kuning** pada kalimat kunci (035, 036).
- Selalu tulis sumber ("Source: EdgeProp, 3 Aug 2025") di kanan-bawah atau pada eyebrow.

## 11. Sound effect [Terukur: pustaka asli + pencocokan ke video]
**Pustaka resmi** (folder `assets/sfx/`, 12 file): Click (0.37 s), Pop (0.72 s), Whoosh (0.36 s), Whoosh 2 (0.57 s), Whoosh 3 (0.14 s), Ding (1.6 s), Ding 2 (2.7 s), Ding 3 (2.0 s), Ka ching (2.5 s), Snapshot (1.7 s), Typing Keyboard (8.1 s), Typing Apple (22.7 s).
**Pencocokan ke video** (korelasi audio; skor ≥0.75 dianggap cocok yakin):
- **Click**: 034 di 13.8, 224.8, 563.9, 684.9 s. (13.8 s bertepatan dengan cut layar.)
- **Whoosh 2**: 034 di 288.4 s; 036 di 2.6 dan 230.3 s (288.4 s di 034 bertepatan dengan cut layar).
- **Whoosh**: 036 di 303.2 s.
- Pop, Whoosh 3, Ding 1–3, Ka ching, Snapshot, Typing: **tidak terdeteksi** di keempat video (belum tentu tidak dipakai — bisa tersamar ucapan/dimodifikasi).
**Kesimpulan**: SFX **jarang** (hanya beberapa kali per video), pendek, jatuh tepat di titik cut atau munculnya elemen: **Whoosh** untuk pergantian layar/slide, **Click** untuk elemen kecil muncul. Tidak ada SFX di tiap kata/elemen.
**Aturan**: maksimal ±1 SFX tiap 30–60 detik; SFX tidak melebihi level ucapan; sting logo tidak ditumpuk SFX.
**[Belum pasti]**: aturan pemakaian Ding/Pop/Ka ching/Snapshot/Typing (belum terlihat di referensi; boleh dipakai hemat untuk angka/uang/foto/teks bila dibutuhkan, tetapi itu keputusan baru, bukan dari referensi).

## 12. Checklist sebelum export
1. 1920×1080 / 25 fps, −16 LUFS, puncak ≤ −1 dBFS.
2. Warna hanya dari palet; kata kunci judul emas.
3. Lingkaran Surya sama ukuran/posisi di semua slide; materi tidak menyentuhnya.
4. Caption 44 px di ±y1003, 1 baris, tidak tertutup pil/kartu.
5. Maksimal satu overlay besar per layar; wajah tidak tertutup.
6. Sorotan: kotak merah (chart/tabel) atau kuning (kutipan); sumber tertulis.
7. CTA + subscribe + kartu logo dengan sting yang sama di akhir.

## 13. Perlu dikonfirmasi dengan Surya / file project
- ~~Setujui nilai [Standar]~~ → sudah disetujui (25 fps, −16 LUFS, lingkaran ≈600 px, caption 44 px).
- Nama font pasti dan animasi caption.
- Jump cut/zoom di talking head. (Logo sound, logo, dan pustaka SFX sudah ada di `assets/`.)
- File template (project DaVinci / preset overlay) bila ada, agar semua angka bisa dipastikan.

## 14. Template overlay
Paket PNG transparan + sumber HTML ada di folder `templates/` (lihat `templates/README.md` dan `templates/preview.png`). Kartu logo + sting ada di `assets/logo/`, pustaka SFX di `assets/sfx/` (lihat `assets/README.md`).
