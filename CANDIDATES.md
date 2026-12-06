# CANDIDATES — Best AI Video Formula for Animation (u-keen-pika-30)

Audit QC K1. 10 kandidat, duel pairwise memakai 5 kriteria juri berurutan:
(1) formula lengkap, (2) character lock, (3) sound lock, (4) quality lock, (5) clarity/repeatability + scene-by-scene.
Gate: entry.txt 1–1000 karakter; tie-break byte lebih kecil lebih baik; 510 submission; blind rounds.

## Kandidat

### 1. Pika 2.2 Ingredients-to-Video + ElevenLabs + CapCut — PEMENANG
- Premis: tiap scene = 1 call Pika Ingredients dengan ref image Milo + lantern + umbrella; suara = ElevenLabs voice ID per karakter; edit CapCut.
- Detail konkret: seed 421337, 1080p, 24fps, 9:16, 10 dtk/scene, motion 5/10, neg prompt tetap, voice Milo=warm-meow-V1.
- Duel: kalahkan #2 (audio native Pika SFX + voice ID lebih eksplisit; ingredients 10 vs Elements 4), #3 (seed tetap + ref image lebih kuat), #4 (rerun besok tanpa setup lokal), #9/#10 (tool chain spesifik).
- Status: DIBANGUN (#1).

### 2. Kling 2.0 Elements + ElevenLabs + DaVinci Resolve — Finalis #2
- Premis: Elements multi-ref (max 4 gambar) + motion brush + camera control; suara ElevenLabs; edit DaVinci.
- Detail konkret: seed via API, 1080p, 24fps, 10 dtk, motion brush pada scarf/lantern.
- Duel: kalah dari #1 — tanpa audio native (rantai suara 2 langkah lebih panjang), ingredient max 4 (lantern+umbrella+style tidak muat sekaligus), nama sponsor "pika" tidak selaras.
- Status: finalis, tidak dibangun.

### 3. Veo 3.1 / Flow + Gemini voice — Finalis #3
- Premis: Veo 3.1 hasilkan dialog+SFX+musik native dalam satu generasi; Flow ingredients untuk ref.
- Detail konkret: 1080p, 24fps, 8 dtk/scene, prompt audio tertulis di tiap scene.
- Duel: kalah dari #1 — Veo tidak punya fixed seed publik yang stabil (character lock kriteria 2 lebih lemah), voice bukan ID yang bisa dikunci per karakter, ref image Flow lebih lemah dari Ingredients.
- Status: finalis, tidak dibangun.

### 4. ComfyUI lokal (SDXL+PixarXL, AnimateDiff v3, IPAdapter FaceID) — Eliminasi
- Premis: kontrol penuh node-based; FaceID kunci wajah Milo.
- Detail konkret: checkpoint PixarXL, AnimateDiff v3, IPAdapter FaceID weight 0.8, 24fps.
- Duel: kalah dari #1 di kriteria 5 — kreator biasa tidak bisa rerun besok tanpa GPU + install node; setup 1–2 jam vs 10 menit. Beberapa kompetitor sudah pakai jalur ini (judul "MILO v1 Tools: ComfyUI…"), jadi tidak diferensiasi.
- Status: eliminasi (repeatability lemah).

### 5. Runway Gen-4 + Act-One + ElevenLabs — Eliminasi
- Premis: Gen-4 references untuk karakter; Act-One untuk gerak wajah dari video aktor.
- Detail konkret: 720p/1080p, 10 dtk, Act-One drive video.
- Duel: kalah dari #1 — Act-One butuh rekaman video aktor (bukan rerun murni dari formula), seed kurang eksplisit, rantai 3 tool + 1 rekaman = kriteria 5 lemah.
- Status: eliminasi.

### 6. Hailuo / MiniMax + Hailuo audio — Eliminasi
- Premis: prompt subjek konsisten ("same orange tabby…") + audio Hailuo.
- Detail konkret: 720p, 25fps, 6 dtk/scene.
- Duel: kalah dari #1 di kriteria 2 — tanpa seed tetap yang kuat dan tanpa ref image multi-objek; drift karakter antar-scene paling tinggi.
- Status: eliminasi.

### 7. Sora 2 storyboard + seed — Eliminasi
- Premis: storyboard multi-shot Sora 2, seed per shot.
- Detail konkret: 1080p, 10 dtk, cameo karakter.
- Duel: kalah dari #1 — seed Sora tidak dijamin stabil antar sesi; suara harus ditempel terpisah (kriteria 3 dua langkah); cameo butuh video referensi.
- Status: eliminasi.

### 8. Luma Dream Machine + character ref — Eliminasi
- Premis: keyframe start/end + 1 character reference image.
- Detail konkret: 1080p, 24fps, 5–10 dtk, modify-mode.
- Duel: kalah dari #1 di kriteria 2 — hanya 1 ref image (Milo saja; lantern/umbrella tidak terkunci), drift antar-scene tinggi.
- Status: eliminasi.

### 9. Tool-agnostic (prompt + seed + ref, tool apa saja) — Eliminasi
- Premis: formula netral tool; kreator pilih tool sendiri.
- Detail konkret: template prompt + seed + ref image generik.
- Duel: kalah dari #1 di kriteria 1 — tanpa tool chain + setting bernama, juri menilai "formula lengkap" lebih rendah; terlalu vague untuk diulang persis.
- Status: eliminasi (vague).

### 10. "Paste the Locks" prompt-only — Eliminasi
- Premis: hanya template teks + daftar kunci, tanpa tool chain.
- Detail konkret: template prompt + seed + voice note.
- Duel: kalah dari formula lengkap mana pun di kriteria 1 (brief juri: formula tanpa tool chain/settings "loses to any full formula"). Judul kompetitor "Paste the Locks" sudah memakai sudut ini.
- Status: eliminasi.

## Hasil duel (ringkas)
- #1 > #2 > #3 > #4/#5 (semi-final internal): #1 vs #2 = #1 menang kriteria 2 (ingredients 10) + 3 (voice ID + SFX native); #1 vs #3 = #1 menang kriteria 2 (seed tetap).
- Finalis: #1, #2, #3. Dibangun hanya #1.
