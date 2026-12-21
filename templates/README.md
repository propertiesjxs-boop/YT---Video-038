# JxS Overlay Templates

PNG transparan 1920×1080 (`out/`) siap dipakai di DaVinci Resolve / NLE lain. Sumber HTML dapat diedit teksnya lalu dirender ulang. Pratinjau: `preview.png`.

| File | Fungsi | Posisi kunci (1080p) |
|---|---|---|
| 01_slide_circle | Slide materi + lingkaran Surya | lingkaran Ø600, pusat (1600,555); materi x80–1280; judul kiri-atas |
| 02_card_overlay | Kartu ✓/✗ di atas footage | kanan-atas x1145–1815, y170–490 |
| 03_lower_third_pill | Info singkat (preview/booking) | tengah, y≈840 (di atas caption) |
| 04_kinetic_punch | Hook huruf kapital besar | tengah-atas |
| 05_kinetic_label | Label konteks 2 baris | kanan-atas (jangan kiri: bertabrakan dengan tanaman) |
| 06_section_card | "PART n" + judul bagian | tengah, latar terang |
| 07_cta_whatsapp | CTA WhatsApp | tengah, y≈840 |
| 08_caption_reference | Panduan caption 44 px | baseline y≈1004 (hanya referensi; caption asli dari subtitle) |
| 09_subscribe_pill | Tombol subscribe | tengah, y≈880 |
| 10_name_tag | Tag nama "SURYA · JxS REALTY" | kiri-atas |

## Cara pakai
1. Ubah teks di file `.html` (kata kunci emas: `<em>` atau `class="gold"`).
2. `node render.js` (butuh Playwright) → PNG baru di `out/`.
3. Taruh PNG di track di atas footage; video Surya untuk lingkaran ditaruh di bawah `01` dengan crop bulat Ø600.

## Logo & SFX
Kartu logo + sting siap pakai ada di `../assets/logo/`; pustaka SFX di `../assets/sfx/`.

## Belum ada di paket (butuh aset/keputusan)
- Animasi masuk/keluar (belum bisa dipastikan dari referensi).
- Chart/tabel: dibuat per video; gunakan palet di `tokens.css`, sorotan kotak merah / highlighter kuning.
- Font: Poppins (OFL) dari Google Fonts; kemiripan dengan referensi belum dikonfirmasi 100%.
