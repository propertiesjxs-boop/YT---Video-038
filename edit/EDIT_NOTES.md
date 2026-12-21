# Video 038 · Dorset Gardens: 3 Reasons People Say Don't Buy — catatan edit v1

Sumber: `Video 038.MP4` (18:31, 1080p25 HEVC) · Script v15 (editor) · aset Editor Assets (14 PNG) · guideline `YT---Video-037` branch `claude/gallant-volta-11nh9w`.

## Hasil
| Item | Nilai |
|---|---|
| Durasi | **14:04.96** (13:54.96 isi + 10 s end screen) |
| Format | 1920×1080, 25 fps, H.264 + AAC 48 kHz stereo 256k |
| Loudness | **−16.0 LUFS** integrated, true peak −1.5 dBFS |
| File | `output/Video038_DorsetGardens_v1.mp4` (tidak di-commit; 517 MB) |

## Yang dikerjakan (sesuai Fixed Editor Rules)
1. **Tanpa subtitle terbakar.** Tidak ada caption di video.
2. **Jump cut**: semua jeda > 0,15 s dipotong (379 potongan). Retake/salah ucap dibuang, yang dipakai take terakhir:
   - "because I've worked with many clients in career, study, competition…" dan retake "I don't want to get cancelled / if you want to find out more"
   - "This video is for you." (false start), "Developers are UOL, SingLand." (retake)
   - "…the highest profit is, sorry," · "And there's a long story for this" · "I mean, it's so obvious" · "But generally, apple to apple…" (pengulangan)
   - "But for primary school, basically, I'm sorry, short," · "If you know they ignore that, right?"
   - "I'm not saying it's not good." · "Now, objection number 2" (salah sebut) · "So some of the buyers might not be very ready yet…" (pengulangan) · "if you feel like I'm a mis-kind of agent" (retake)
   - Tangensial: preview/CNY di bagian 2 (≈14 s; tanggal preview tetap dibahas di bagian 8).
3. **Tanpa intro sting**, mulai di kata pertama. Logo baru JxS hanya di end screen.
4. Semua EDITOR #1–#37 dipasang (screenshot/kartu + lingkaran face-cam Ø600 di (1600,555), white side card, floating text, lower third, subscribe). Tanpa stock footage.
5. **Music bed**: "Lofi Fusion Background Music" (Freesound #655516, **CC0**), −25 LU di bawah suara, fade in/out. SFX hanya di kotak hijau (Pop, Whoosh 2, Ding, Click, Ka ching dari pustaka JxS), level halus (puncak −17 dBFS).
6. **Punch-in zoom** (1.12×) di awal tiap section + beberapa variasi zoom di 60 detik pertama (perubahan visual tiap ±5 s). Sebutan nomor section ("moving on to objection number 2", "Now, objection number 3") dipotong, diganti floating text OBJECTION 2/3.
7. Objection 3: hanya Surya + kartu teks.
8. End screen 10 s: animasi logo JxS + sting → logo still (ruang untuk elemen end screen YouTube). Tag nama "SURYA · JxS REALTY" saat "My name is Surya".

## Keputusan yang perlu dicek Surya
- **Durasi 14:05 vs target ~12:15.** Surya bicara ±3.600 kata (script 2.759), jadi isi yang tidak di script hanya dipotong jika retake/pengulangan. Kandidat potong berikutnya bila ingin lebih pendek: opini Tanah Merah (≈10 s), "City Square is a condo I'm also considering" (≈6 s), "I'm staying in a freehold condo with my parents" (≈4 s), "they apply to… life in general" (≈5 s), diskusi land price Upper Changi/Lorong Puntong (≈30 s).
- **#21 "hold until SJI Junior"**: kalimat SJI ada setelah side card #22, jadi screenshot sekolah ditahan sampai #22 muncul.
- **#9** e-book: cover + lingkaran, lower third "FREE E-BOOK · Pinned comment · WhatsApp Surya" di bawah lingkaran.
- Kartu screenshot yang lebar (02, 11, 15, 16, 17, 18, 26, 27, 29) diperkecil 87% agar tidak tertimpa lingkaran.
- Floorplan 27 memuat label stack "#02-29 to #30-29" dari aset asli (bukan unit klien).
- Upload YouTube (Unlisted) **belum** dilakukan: belum ada akses YouTube dari sesi ini.

## Cara render ulang
`edit/scripts/`: `transcribe.py` (Whisper small.en) → `edl.py` (potongan) → render base cut (select filter) → `gfx.py` + `render.js` + `steps.py` (overlay PNG) → `spec.py` (cue per kata) → `audio.py` (mix) → `compose.py` + `run.py full out.mp4 18 medium`.
Overlay PNG ada di `edit/overlays/`; kontak QA di `edit/qa_contact_*.jpg`.

---

# v2 — Opening hook baru (0:00–0:36)

## Analisis hook video referensi (folder Drive "hook refs")
| Ref | Teknik yang terlihat |
|---|---|
| r0 | Kata kunci besar ditaruh di belakang subjek; label tempat mengapit kepala; transisi blur; kartu agenda |
| r1 (JxS sendiri) | Gradien gelap di satu sisi + baris konteks kecil putih + baris besar bertumpuk dengan kata emas ("who is going to buy from me"); angka besar + baris konteks |
| r2 | Background digelapkan agar teks terbaca; satu kata aksen; transisi blur ke kartu chart |
| r3 | Judul dipecah mengapit kepala; kartu diagram yang dibangun bertahap |
| r4 / r5 | Teks muncul **per kata sinkron dengan ucapan**, dua tingkat (kecil + besar), satu kata warna aksen |
| r6 | Baris konteks kecil + kata kunci besar, reveal per kata dengan blur; footage mengecil jadi kartu |
| r7 | Ikon/baris dengan pop satu per satu; struktur "all you need to know are / 6 POWER WORDS" |

**Pola yang paling efektif:** (1) reveal per kata sinkron suara, (2) hierarki dua tingkat: konteks kecil → kata kunci besar, (3) satu kata aksen berwarna, (4) area teks digelapkan agar kontras, (5) ganti beat tiap 1–3 s, (6) transisi blur/scale, (7) daftar agenda yang muncul satu per satu.

## Yang diterapkan (tetap dalam brand JxS)
- **Font hanya Poppins** (400/600/700/800). **Warna hanya** putih, navy #1B263A/#0F203C, emas #C09A2B (#CE9F29 di atas footage untuk kontras). Tidak ada font/warna baru.
- **Satu titik anchor untuk semua teks:** kolom kanan-atas x 1460–1824 (batas kanan = title-safe 1824), atas y 80. Garis aksen emas 5 px di x 1436 tumbuh mengikuti teks yang sudah muncul.
- **Beat (per kata, sinkron ucapan):**
  - 0.0 "If you're looking at" → **DORSET GARDENS** → eyebrow emas FARRER PARK · D8
  - 2.8 "You probably have" → **3** (emas, pop) **OBJECTIONS** → "in your mind right now."
  - 6.0 OBJECTION 01 · "So expensive…" → **WHO WILL / BUY (emas) FROM / ME?**
  - 9.2 Aset #2 masuk dengan scale+fade, lingkaran face-cam pop-in; judul slide "OBJECTION 02 / Why not **City Square** Residences?" + garis bawah emas tepat saat Surya mengucapkan "City Square"
  - 15.8 OBJECTION 03 · "Farrer Park…" → **IF YOU KNOW, / YOU KNOW.** (emas)
  - 21.6–32.9 tanpa teks, punch-in zoom 1.12× bergantian di titik jump cut
  - 32.9 Kartu putih JxS "IN THIS VIDEO / 3 OBJECTIONS" dengan baris 01/02/03 muncul bersamaan dengan pop SFX yang sudah ada
- **Animasi:** tiap kata fade + naik 18 px + blur 12→0 (0.28 s, ease-out); keluar fade + naik 12 px + blur (0.2 s). Tanpa efek lain.
- **Gradien navy** di sisi kanan (maks 58%) **dipotong mengikuti siluet Surya** (segmentasi MediaPipe per frame), jadi tidak pernah menutupi kepala/badan/tangan.
- Zoom dimatikan saat ada teks, agar posisi teks tetap sesuai perhitungan jarak.

## QA posisi (otomatis, per frame)
Jarak minimum antara kotak teks dan mask tubuh Surya (termasuk tangan yang blur karena gerak), 451 frame berteks:
- **Minimum 49 px** hanya 2 frame (8.12–8.16 s, tangan diangkat sekilas saat "who will buy"), **persentil-5 = 246 px**. Tidak ada teks yang menyentuh Surya.
- Kartu "In this video": ≥ 99 px.

File: `edit/hook_v2/` (`hook.py` renderer, `qa.py` cek jarak, `render_blocks.js`/`card.js` teks Poppins, `seg.py` segmentasi). Audio tidak berubah dari v1.
