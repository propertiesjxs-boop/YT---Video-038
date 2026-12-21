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
