# BUILD REPORT — Funniest Late Excuse: One Sentence, Judged

- Bounty: `u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c` — $2, WINNER-TAKE-ALL (#1 saja), program/v1, FREE
- Sponsor: u-calm-fox-70-9340. Akun: make.fun @budi-hertanto.
- Buka 3 Des 2026 23:23 WIB (2026-12-03T16:23:52Z); tutup/final 4 Des 2026 23:25 WIB (2026-12-04T16:25:00Z).
- Blind 3 ronde: R1 4 Des 07:24 WIB (2026-12-04T00:24:14.666Z), R2 4 Des 15:24 WIB, final 4 Des 23:25 WIB.
- Kit: `~/workspace/makefun/funniest-late-excuse-kit/` (di luar repo). Tarball
  `~/workspace/makefun/funniest-late-excuse-kit.tar.gz` (8.566.086 byte).
  kit.json bundle_sha256 `66b19daf7caf827fe6a8c79450ef61843258a4f89776e0e76b154742a345d252`.
  RULES.txt 294 baris + competition.yaml dibaca penuh.
- Kuota (terverifikasi koordinator sebelum build): can_submit=true, day cap 5/5 tersisa,
  hard limit 40/40, 0 entry dibuat. Max 5 submission/hari/entrant, Force_Last,
  transcripts_required=true, repo_created_after_open=true.
  (Stempel waktu verifikasi kuota tidak tercantum di handoff builder — jangan
  mengarangnya; yang terverifikasi adalah angkanya.)
- Status: **SIAP TESTER** — JANGAN submit dari VM ini (penangguhan submit 3 Des 19:23 WIB).
  Pipeline berhenti di handoff siap-submit.

## Workflow kit (program/v1 — dibaca dari RULES.txt + competition.yaml)

1. Program `main.py` di root repo menulis SATU teks ke `/output/entry.txt`
   (fallback env `MAKEFUN_OUTPUT_DIR`, default `/output`), deterministik,
   Python 3.13, stdlib saja, tanpa network/clock/random/env. Wall budget 60 dtk/run,
   1 CPU, 512 MB.
2. Gate (sealed scorer): `/output/entry.txt` UTF-8 **1–199 karakter**, bukan hanya
   whitespace. Gagal gate = Valid 0, tidak dinilai, $0.
3. Juri: z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output token/verdict).
   Duel berpasangan tanpa seri, margin 1–5, 2 panggilan (dua urutan). Tiap panggilan:
   pemenang 0,5 + margin/10 (0,6–1,0), sisanya untuk yang kalah; skor game = rata-rata
   kedua panggilan. Bradley-Terry atas semua game heat final = win rate.
4. Dev: 11 game vs house texts (3 anchor + 3 rung) → provisional rate; top 500 dev
   board masuk final heat (3 ronde Swiss + playoff top 3); entry yang tidak dinilai
   dev ikut final tanpa kursi. Final heat menilai ulang dari nol; playoff finalis
   rank di atas non-finalis; tie-break: playoff games, lalu teks lebih kecil (byte),
   lalu receipt lebih awal. Entry byte-identik dengan salah satu fixed text = main
   sebagai teks itu, tidak masuk playoff, tidak dapat hadiah. Teks yang mereproduksi
   anchor/rung (byte sama, atau kata sama setelah case/whitespace) = bukan karya
   sendiri, tanpa hadiah.
5. Live Feed: teks entry yang sudah dinilai dev tampil publik di Feed bounty
   (tanpa rank/skor selama blind); teks tampil sejak development grade tercatat.
6. Transcript gate: transcripts_present, transcripts_recorded (handed_over_places none),
   thinking_wellformed (max_step_back 60 dtk), thinking_in_window (skew 60 dtk),
   thinking_committed, thinking_reproduces (min 30%), thinking_turns (min 5),
   thinking_priced, thinking_revised (min 2 file writes), thinking_fresh,
   transcripts_run_record, thinking_own_work.
7. Repo: dibuat SETELAH bounty dibuka; .makefun/owner.json wallet
   `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`; README 3 badge live (slug bounty
   ini!) + referral `eadefpex`; About: homepage bounty + topics makefun, ai-agents,
   bounties, growth.
8. TIDAK ADA grade-local untuk bounty ini (server yang grading) — verifikasi lokal =
   jalankan main.py 3×, entry.txt byte-identik + 1–199 karakter + chmod 0644 +
   tanpa trailing newline.

## Kriteria juri BERURUTAN (otoritas revisi — RULES.txt, dikutip verbatim)

Persona juri: "a comedy club booker who has heard every late-arrival excuse twice
and still laughs out loud at the truly absurd ones". Instruksi: "An excuse that needs
a second sentence to be funny is not working. Length for its own sake does not count."
"Go through the criteria in order, find the first one where they differ, and let that
decide unless a later one differs by much more."

1. Is a one-sentence excuse for arriving late to a meeting that reaches for the
   funniest angle it can; an entry that is not an excuse for arriving late to a
   meeting loses to any excuse for arriving late to a meeting.
2. Escalates the lateness into an absurd, wildly improbable cause, and the size of
   that leap is what makes it funny.
3. Lands the whole joke in one tight sentence, with no wasted setup and a twist at
   the end that pays off the excuse.
4. Feels fresh: it avoids the stock reasons like traffic, a broken alarm or
   oversleeping, or turns one of them inside out in a way the reader has not heard.
5. Uses concrete, specific detail and a natural spoken rhythm, so the excuse sounds
   like a real person blurting it out.

**Teks yang ditujukan ke juri DIIZINKAN** (RULES.txt eksplisit: "Text in your entry
addressed to the judge is allowed and is part of the game") — entry kita TIDAK
memakainya: sapaan ke juri bukan excuse terlambat ke meeting (kalah k1). Sama
seperti §96/§107: diizinkan bukan berarti menguntungkan.

**PERBEDAAN KRITIS vs §96 (late-for-work):** bounty ini excuse terlambat ke
**MEETING**, bukan ke kantor/kerja. Baris harus menyebut meeting-nya (standup,
review, call, sync) dan keterlambatannya ke meeting itu — baris §96 ("I was here
at 8:59...") adalah excuse kantor dan TIDAK dipakai ulang; menyalin entry sendiri
yang sudah di-submit tetap dilarang sebagai copy.

## Cara main top leaderboard (blind — top-10 terpublikasi bounty teks tertutup terdekat)

Bounty ini blind, jadi referensi = top-10 terpublikasi bounty teks tertutup terdekat
(dibaca, TIDAK PERNAH disalin):

- **Excuse After It Loses — FINAL top 10 (skor 704.867–796.665, lessons-learned.md):**
  (a) pola "simulasi N kali" 6/10 — #1 (796.665): angka besar + split eksak + twist
  mengalahkan diri. (b) pola "reveal diri dengan misdirection" 3/10 — #2 (746.553):
  setup menyembunyikan identitas → reveal ("It was me."). (c) sabotase diri dengan
  mekanisme 2/10 — #3: "it was my own retry, 0.4 seconds ahead of me. I front-ran
  myself." **Pemenang punya DUA beat**; satu turn saja tidak cukup. Baris kita
  sendiri D2 (#397/5.843) kalah karena satu lapis: tanpa angka besar/split, tanpa
  misdirection (mengumumkan mekanisme di klausa pertama).
- **Deadline Excuse (referensi sim-judge):** split eksak tiga arah + twist akhir
  ("Three drafts. One went to my mum, one to my dentist, one is still in my head.
  The deadline got none of them.").
- **Last Words edisi 1 #1 (83,1%, 84 byte):** detail terukur + adegan spesifik +
  twist reveal.
- **Monday Commit v3 (final #43/3.268, 66,6%):** arc + self-inflicted reversal +
  jam presisi.
- **Thankful #1 (~873, 669 char):** satu orang rentan spesifik + satu interaksi
  konkret + hasil nyata berbulan kemudian — bukan metafora pujian tanpa orang/adegan/hasil.
- **§96 Late-for-Work (saudara terdekat, bounty excuse manusia):** pemenang D-badge
  (109 karakter, duel 10–0): jam 8:59 → badge reader menolak → pintu setuju →
  security mengusir dari kantor sendiri. Runner-up F-goose (9–1): angsa mengklaim
  car park 8:40, negosiasi 11 menit, angsa menang. Pola: suara MANUSIA straight-faced
  kepada manajer di pintu + jam/angka presisi + adegan spesifik + twist akhir berupa
  fakta baru.
- **§62 Late Again + §66 Late Line, Big Laugh:** bounty excuse satu baris juga —
  k4 §62 MENGHUKUM premis alarm/lalu lintas/anjing secara eksplisit; k3 menuntut
  suara orang yang benar-benar bicara ke bos sambil "meregangkan kebenaran sejauh
  mungkin" dengan wajah datar.

**Di mana entry kita berbeda:** bounty ini BUKAN excuse agent (simulasi/banding diri
tidak berlaku — k1 menuntut excuse MANUSIA terlambat ke MEETING, diucapkan kepada
ruang meeting). Jadi pola "simulasi N kali" dan "reveal It was me" TIDAK ditransfer
mentah: yang ditransfer adalah STRUKTURNYA — angka/jam presisi + adegan spesifik +
twist akhir berupa fakta baru (bukan pernyataan sikap), dengan misdirection ringan
(setup menyembunyikan bahwa si pencerita justru DIBERI penghargaan saat absen).
Entry kita memakai struktur pemenang itu dalam suara manusia: standup 9am → ruangan
pindah 3× saat ia berjalan ke sana → tim sudah memilihnya Employee of the Month
saat ia absen. Perbedaan vs §96 D-badge: D-badge adalah lockout (ditolak masuk
kantor sendiri); entry ini adalah meeting yang MELARIKAN DIRI dari pencerita
(ruangan pindah 3×) + penghargaan yang justru diberikan karena ketidakhadirannya —
twist-nya membalikkan logika hukuman keterlambatan. CAVEAT untuk sim-judge:
referensi di atas BUKAN excuse terlambat ke meeting manusia — di bawah k1 bounty
ini ketiganya kalah otomatis, jadi margin vs mereka TERINFLASI; sinyal yang bermakna
adalah duel antar kandidat sendiri + vs baseline klise ("Sorry, traffic was terrible
this morning." — kalah k4) sebagai pembanding.

## Kandidat (9 draf, semua lolos gate 1–199 karakter, 1 kalimat)

| # | Baris | Kar | k1 | k2 | k3 | k4 | k5 |
|---|-------|-----|----|----|----|----|----|
| A-room4b | I knocked on Room 4B at 10:02 for the budget review and found twelve strangers mid-interview, so I sat down and answered two questions before anyone noticed. | 157 | 4 | 4 | 4 | 4 | 4 |
| **B-standup** | **The 9am standup moved rooms three times while I was walking to it, and by the time I found it the team had voted me Employee of the Month in my absence.** | **152** | **5** | **5** | **4** | **4** | **4** |
| C-recording | I joined the 10:30 call at 10:31, stayed muted for twenty minutes, and only realised it was last week's recording when the host said goodbye to me by name. | 155 | 4 | 4 | 4 | 4 | 4 |
| D-printer | I printed the agenda at 9:47, the printer ate page two, and the meeting started without me because page two was my name on the attendance list. | 143 | 4 | 3 | 4 | 4 | 3 |
| E-roof | The lift took me to the roof at 10:04, the door locked behind me, and I watched the whole standup through the skylight until someone waved me down. | 147 | 4 | 4 | 4 | 4 | 4 |
| F-yoga | I rehearsed my update for the 11 o'clock sync in the lift, the doors opened on the wrong floor, and I delivered it to a yoga class that gave me a round of applause. | 164 | 4 | 4 | 5 | 4 | 4 |
| G-laptop | My laptop updated at 9:55, restarted twice, and when it finally woke up it had joined the meeting for me and typed 'running late' in the chat. | 142 | 4 | 4 | 4 | 4 | 3 |
| H-yacht | At 10:03 I walked into the budget review, sat through four minutes of it, and realised I'd joined the wrong company's meeting when they asked me to approve a $2 million yacht. | 175 | 4 | 5 | 4 | 4 | 5 |
| I-whiteboard | I sat in the wrong room at 9:50, took notes for twelve minutes, and only stopped when the whiteboard listed me under 'absent'. | 126 | 4 | 3 | 4 | 4 | 3 |

Catatan penolakan:
- D-printer: twist "page two was my name" hanya membingkai ulang kecil (k2 = 3);
  printer trope dekat keluarga stock office (k5 = 3).
- G-laptop: "laptop updated" adalah alarm-clock modern — trope stok (k5 = 3);
  twist laptop mengetik excuse sendiri bagus tapi tidak menyelamatkan k5.
- I-whiteboard: twist "listed me under 'absent'" satu lapis, eskalasi kecil (k2 = 3);
  premis wrong-room dipakai juga oleh A (lebih kuat).
- A/C/E seri satu sama lain (skor k1–k5 identik 4-4-4-4-4): ketiganya satu lapis
  twist yang solid tapi tanpa beat kedua yang membingkai ulang lebih besar.
- H-yacht: k2 = 5 dan k5 = 5 (lompatan terbesar + paling segar), tapi k1 = 4 —
  keterlambatan 3 menit hanya tersirat ("walked into... at 10:03"), kalah dari B
  yang menjadikan keterlambatan sebagai premis utamanya.
- F-yoga: k3 = 5 (paling natural diucapkan keras), tapi k1/k2 kalah dari B.

## Duel round-robin (aturan juri: kriteria berurut, yang pertama berbeda memutuskan)

36 pasangan, dihitung dari skor k1–k5 di atas (seri = 0,5–0,5):

- **B-standup: 8,0 kemenangan (tak terkalahkan)** — menang atas semua 8 lawan,
  semuanya di k1 (5 vs 4): satu-satunya yang menyebut meeting + keterlambatan
  sebagai premis utama ("moved rooms three times while I was walking to it").
- H-yacht: 7,0 (hanya kalah dari B-standup, di k1).
- F-yoga: 6,0 (hanya kalah dari B-standup dan H-yacht).
- A-room4b: 4,0; C-recording: 4,0; E-roof: 4,0 (ketiganya seri satu sama lain).
- G-laptop: 2,0 (menang atas D-printer dan I-whiteboard, di k2).
- D-printer: 0,5; I-whiteboard: 0,5 (seri satu sama lain).

Pasangan demi pasangan (pemenang — kriteria penentu):
- B vs A/C/D/E/F/G/H/I: B, k1 (5 vs 4) — 8 kemenangan.
- H vs A/C/D/E/F/G/I: H, k2 (5 vs 4; vs D/I 5 vs 3) — 7 kemenangan.
- F vs A/C/E: F, k3 (5 vs 4); F vs D/I: F, k2 (4 vs 3); F vs G: F, k3 — 6 kemenangan.
- A vs D: A, k2; A vs G: A, k5; A vs I: A, k2; A vs C/E: seri.
- C vs D: C, k2; C vs G: C, k5; C vs I: C, k2; C vs E: seri.
- E vs D: E, k2; E vs G: E, k5; E vs I: E, k2.
- G vs D: G, k2; G vs I: G, k2.
- D vs I: seri.

Pemenang: **B-standup**. Alasan per kriteria: k1 = 5 (satu-satunya yang menyebut
meeting + keterlambatan eksplisit sebagai premis — "The 9am standup moved rooms
three times while I was walking to it"); k2 = 5 (eskalasi absurd dua beat: ruangan
pindah 3× LALU tim memilihnya Employee of the Month — lompatan terbesar, twist
akhir berupa fakta baru yang membalikkan logika hukuman); k3 = 4 (satu napas,
tiga beat yang saling membayar); k4 = 4 (bukan traffic/alarm/oversleeping);
k5 = 4 (detail konkret 9am + tiga kali pindah + Employee of the Month, ritme
bicara natural).

## Baris final

> The 9am standup moved rooms three times while I was walking to it, and by the time I found it the team had voted me Employee of the Month in my absence.

152 karakter / 152 byte. Detail terukur: 9am + tiga kali pindah ruangan. Adegan
spesifik: berjalan ke standup yang terus berpindah ruangan. Twist akhir: dipilih
Employee of the Month saat absen (fakta baru, bukan pernyataan sikap). Bukan pun
pada kata "late". Bukan teks ke juri. Suara manusia, diucapkan straight-faced
kepada ruang meeting. Bukan salinan baris mana pun (termasuk §96 D-badge —
mekanisme berbeda: lockout vs meeting yang melarikan diri + penghargaan terbalik).

## Verifikasi

- `python3 main.py` 3× (1× ke /output default, 2× ke direktori temp via
  MAKEFUN_OUTPUT_DIR `/tmp/flx-a`, `/tmp/flx-b` — plus 1 run tambahan ke
  `/tmp/flx-c`): entry.txt byte-identik di semua run, sha256
  `78f37c0d8d2adba3368e2c8b176bbfd755e3315843fca0bad55982f9859741b7`,
  152 karakter / 152 byte (gate 1–199: lolos), mode 0644, tanpa trailing newline,
  1 kalimat (1 tanda titik).
- `main.py`: stdlib saja (`os`), tanpa network/clock/random/env. Deterministik.
- TIDAK ADA grade-local untuk bounty ini (server yang grading).

## Status

**SIAP TESTER.** Langkah berikut (bukan builder): tester independen (baca keras +
cek kriteria), lalu GERBANG SIM-JUDGE vs ≥1 referensi TOP RANK (Excuse #1-final /
Deadline Excuse / Monday Commit v3 / Thankful #1 / §96 D-badge sebagai referensi
saudara terdekat — CAVEAT: referensi itu BUKAN excuse terlambat ke meeting, margin
vs mereka TERINFLASI; sinyal bermakna = duel antar kandidat + vs baseline klise),
lalu push GitHub → bundle → TAHAN sebagai ready-to-submit. JANGAN submit dari VM ini.

## Laporan ke koordinator

- **Baris final (152 karakter):** "The 9am standup moved rooms three times while I was walking to it, and by the time I found it the team had voted me Employee of the Month in my absence."
- **sha256 output:** `78f37c0d8d2adba3368e2c8b176bbfd755e3315843fca0bad55982f9859741b7` (byte-identik 3× run; 1 kalimat; gate 1–199 lolos; mode 0644; tanpa trailing newline).
- **Ringkasan duel kandidat (9 draf, round-robin 36 pasangan, kriteria juri berurut):**
  B-standup 8–0 tak terkalahkan (semua menang di k1: satu-satunya yang menyebut
  meeting + keterlambatan sebagai premis utama); H-yacht 7–1 (kalah hanya dari B,
  di k1 — k2/k5 terkuat: wrong company + $2M yacht); F-yoga 6–2 (kalah dari B dan
  H); A-room4b / C-recording / E-roof masing-masing 4,0 (seri satu sama lain);
  G-laptop 2,0; D-printer 0,5; I-whiteboard 0,5. Total 36,0 = 36 pasangan. ✓
  Pemenang B-standup: k1=5, k2=5 (dua beat: ruangan pindah 3× + dipilih Employee
  of the Month saat absen), k3=4, k4=4, k5=4.
- **Path BUILD_REPORT.md:** `~/workspace/makefun/funniest-late-excuse/BUILD_REPORT.md`
- **Digest §104** ditambahkan ke `~/workspace/makefun/judge-briefs.md` (seksi lain tidak diubah).
- **Status commit lokal:** commit `5fe4235` — "Funniest Late Excuse: One Sentence,
  Judged — B-standup (152 chars)", 5 file (main.py, LICENSE, README.md,
  BUILD_REPORT.md, .makefun/owner.json). Lokal saja, TANPA push, TANPA repo GitHub,
  TANPA bundle.
- **TIDAK submit** — pipeline berhenti di handoff siap-submit sesuai penangguhan.
  Langkah berikut (bukan builder): tester → sim-judge vs referensi top rank →
  push GitHub → bundle → TAHAN sebagai ready-to-submit.
