# v3push RUN_LOG — main news-image-20261127 v3, target 99,20%

## LANGKAH 1 — ANALISIS PEMENANG (27 Nov ~09:50 WIB)

Leaderboard (2388 entries): #1 99,0336% (01a21a61) · #2 99,0001% (01a21a63 "Honest Meridian") · #3 98,8785% (01a21a6a) · #4 98,7727% (01a21a7a) · #5 98,7487% (01a21a72) · #8 98,6888% (01a21a64). Cutoff #20 98,4958%. v1 97,5354% (#60) · v2 97,4085% (10W-2D-0L).
Artifact top 5 + v1 diunduh ke analysis/ (*.webp) dan dibaca visual langsung; v2 dibaca dari entry.png lokal.

### DNA top 5 (semua skor 98,7–99,0%)
1. **Headline raksasa serif = tanggal** ("Friday 27 November 2026") di 4 dari 5 teratas (#3 pakai "THE WORLD IN ONE PICTURE"). v1 pakai nama koran ("THE WORLD TODAY") — pola tanggal menang.
2. **Numbers strip 6–7 angka besar** tepat di bawah headline (merah/navy, label jelas). Semua top 5 punya. v1 hanya strip pasar di bawah sekali. v2 punya 8 angka (bagus).
3. **Hero 3 scene BESAR bergambar** (#2: grid 14 scene seragam). Semua top 5 punya scene bergambar detail (skyline berlampu, toko Black Friday, tanker berasap, papan catur, timbangan). v1: NOL gambar. v2: 14 scene tapi sekundernya terlalu sederhana (ikon datar: matahari, kotak vote, grafik garis).
4. **Region + fields bar** (#1, #2, #4, #5): chip warna per region + jumlah, plus hitungan fields. v1 cuma "6 CONTINENTS". v2 tidak punya bar region.
5. **UTC timeline** (#1, #3, #4, #5): 6–8 tick berwaktu. v1 tidak ada. v2 punya 6 tick.
6. **Status tag** CONFIRMED/OFFICIAL/REPORTED/CLAIM di tiap cerita utama. v1 tidak ada. v2 punya.
7. **DATE CHECK box berborder merah** (apa yang DIKELUARKAN + metode + legenda). v1 tidak ada. v2 punya tapi tipis.
8. **Peta bernomor pin** — semua top 5. v1 peta kecil gelap, dot tanpa nomor. v2 peta strip tipis, kontras rendah, pin bertumpuk di Eropa/Timur Tengah.
9. **WHY IT MATTERS** per cerita hero (#1, #5). v2 punya.
10. **Jumlah cerita 35–52** (#1: 36, #2: 40, #3: 35, #4: 47, #5: 52). v1: 33. v2: 42 — jumlah BUKAN pembeda (36 mengalahkan 52).
11. **Seleksi cerita SAMA** di semua: Kuwait, Gaza, Black Friday, Jazan, NZ count, UK migration, Depardieu, Gukesh-Sindarov, tanker Ibiza, Trump GDP. Bukan pembeda — PRESENTASI yang membedakan.

### Kenapa v2 kalah (97,41% vs 99,03%) — temuan visual langsung
- v2 SUDAH punya semua elemen struktur, tapi eksekusi lebih "datar": ilustrasi sekunder = ikon, bukan scene; peta strip tipis nyaris tak terbaca; DATE CHECK tipis; ALSO-ON 28 item dalam 2 kolom sempit terasa sesak; sepertiga bawah (also-on + peta + date check) jelas lebih lemah dari sepertiga atas.
- #1: identitas merah/navy/krem konsisten, band masthead merah, WHY IT MATTERS merah, strip MAKE.FUN navy — terasa seperti koran sungguhan yang didesain.
- #2: grid paling bersih, kartu seragam, gutter lega — premium broadsheet.
- #3: hero gelap sinematik — dramatis, striking.
- #5: paling padat informasi (52 cerita) + chip region berwarna.

### STRATEGI v3 — "THE DAY IN FULL"
Bukan tambah cerita, tapi POLISH + HIERARKI + LEGIBILITAS maksimal:
- Masthead band MERAH (ala #1) + headline serif raksasa = tanggal + standfirst merah tebal (3 lead).
- Numbers strip 7 angka (ala #2) + region chips berwarna + fields line (ala #1/#5).
- UTC timeline 8 tick (ala #4).
- Hero 3 scene BESAR dan PALING DETAIL (bangunan berlampu, asap, figur) + tag "killed" merah + WHY IT MATTERS + status chip.
- Grid 10 cerita (2×5) dengan ilustrasi DETAIL per kartu (bukan ikon), body 2 baris, status chip — kartu lebih tinggi dari v2.
- ALSO-ON 31 cerita dalam 3 kolom + tag region (ala #5) — lebih lega dari 2 kolom v2.
- PETA LEBIH TINGGI + kontras tinggi (laut biru muda ala #3, pin bernomor jelas, kiri bawah) + DATE CHECK penuh di sampingnya (ala #1/#2).
- Total: 3 hero + 10 utama + 31 also-on = 44 cerita, 9 region, 19 sumber, 9 fields.
- Render lokal 2x byte-identik → kirim entry.png PRE-RENDERED + main.py copier stdlib-only (pola v2 yang terbukti lolos grading).

## HASIL BUILD (27 Nov ~10:00 WIB)

### Render
- render.py: 2x run → byte-identik, sha256 `b25d2805339af952fcccdc9cfd932982fec97db3c13a44f5139f7825e4686bbe`, 1024x1024 RGB, final y=1008 (border 1016, slack 8px).
- Revisi pasca-lihat (pesan terpisah, thinking_revised):
  1. Bug randint float (hero_w float) → cast int di stars/buildings/crowd + hero_w/card_w int.
  2. Bug scene_jazan y1<y0 di kartu grid 44px → scene grid dinaikkan ke 56px, layout re-budget (hero 214, grid 132/kartu, UTC 38, bottom 112).
  3. UTC: label waktu "14:00" + teks event tick terakhir terpotong di tepi kanan → clamp; event dipendekkan ke 1 baris (dari 2) agar ada ruang napas sebelum hero.
  4. DATE CHECK: baris kepanjangan terpotong di border kotak → dipendekkan jadi 7 baris + wrap() sebagai pengaman.
  5. Hitungan inkonsisten (temuan audit): masthead "6 REGIONS" vs 9 chip + README "10 region, 22 sumber" — SALAH. Dihitung ulang dari data: region Middle East 3 (bukan 4), S Asia 7 (bukan 6); fields line kini mencakup SEMUA 44 cerita (dulu cuma 13): Economy 9, Politics 9, Disaster 7, Sport 6, War 5, Courts 5, Energy 1, Migration 1, Trade 1 (= 44). Masthead kini "44 STORIES • 9 REGIONS • 19 SOURCES • 9 FIELDS", README diperbaiki sama. Semua hitungan terverifikasi via import render.py (regions sum 44, fields sum 44).

### Copier (main.py, stdlib-only, 2 pesan terpisah)
- v1: copy + cek size + sha256 copy-vs-source.
- v2 (hardened): PIN sha256 `b25d2805…` + size 214266 + cek PNG magic/IHDR 1024x1024 sebelum copy, tulis atomik (tmp + os.replace), verifikasi ulang pasca-rename.
- Test 2x: exit 0, sha256 output = pinned, byte-identik dengan entry.png bundel.

### Repo
- GitHub: vora95/makefun-news-image-20261127-v4 (id 1473904639, public, dibuat setelah kompetisi buka 00:00Z ✓).
- .makefun/owner.json wallet = 5goaBcbHQvUSz9q5SAbZPQVNcSZ4NvVWWNJnwHiQZsmb (akun utama).
- README: 3 badge live (kompetisi + rank + reward, repo-path). LICENSE MIT + SPDX. Fonts Liberation Serif/Sans.
- Isi repo: main.py, entry.png, render.py, README.md, LICENSE, fonts/, .makefun/owner.json, RUN_LOG.md.
- JANGAN submit/bundle — parent yang urus.
