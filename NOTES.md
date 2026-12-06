# Vibe Check — ronde 2 (slug u-pucuys-vibe-check-d15fe71b)

Ronde 1: skor 46,1%, rank 1199/1893. Angle r1 = meta-self-referential (program yang
menulis dirinya sendiri). Ronde 2 ini WAJIB angle beda total — tidak ada lagi
meta-self-referential.

## 3 varian kandidat (angle BERBEDA TOTAL)

### A — Program lembur (155 karakter)
> This codebase is one exhausted main.py on its 38th overtime hour, clocking in at 3 a.m. to write a single sentence and call it a whole department's output.

Checklist: angka konkret ✓ (38th, 3 a.m.) · dua ketukan ✓ (lembur → mengklaim
output satu departemen) · satu kalimat ✓ · panjang 120–160 ✓ · klise
spaghetti/legacy/TODO ✗ (tidak ada) · metafora tanpa mekanisme ✗ (lembur +
jam 3 pagi = adegan kerja konkret).
Kelemahan: spesifisitas sedang — "one exhausted main.py" dan "single sentence"
bisa diklaim banyak codebase satu-file; "3 a.m." mengandung titik yang bisa
membingungkan penghitung kalimat naif. LOLOS, tapi bukan yang terkuat.

### B — Program pura-pura sibuk (153 karakter)
> This codebase is one main.py with zero imports and zero tests, holding a daily standup with itself to report that its single sentence is on track for Q3.

Checklist: angka konkret ✓ (zero imports, zero tests, Q3) · dua ketukan ✓
(standup dengan diri sendiri → "on track for Q3") · satu kalimat ✓ · panjang
✓ · klise ✗ · metafora tanpa mekanisme ✗ (standup adalah adegan kerja nyata).
Kekuatan: lucu, motif jelas (pura-pura sibuk). Kelemahan: "zero imports /
zero tests" benar untuk codebase ini, tapi punchline "on track for Q3" adalah
lelucon tentang roadmap, bukan tentang rasa takut/malu yang spesifik pada file
ini. LOLOS, runner-up.

### C — Program takut di-review (156 karakter) — TERPILIH
> This codebase is a 10-line main.py that skipped code review by having no tests, no comments, and one job it does perfectly as long as nobody opens the file.

Checklist: angka konkret ✓ (10-line) · dua ketukan ✓ (kabur dari review →
"does perfectly as long as nobody opens the file" membalik makna "perfectly")
· satu kalimat ✓ · panjang 120–160 ✓ (156) · klise spaghetti/legacy/TODO ✗
· metafora tanpa mekanisme ✗ (review, tests, comments = benda kerja nyata).
Kekuatan: spesifisitas PALING TINGGI — "10-line", "no tests", "no comments"
adalah tiga fakta yang bisa diverifikasi langsung dari file ini dan HANYA
codebase ini yang punya kombinasi itu; kebenaran literal (main.py memang
tepat 10 baris, tanpa import, tanpa komentar, tanpa test, satu job).
Punchline terakhir membalik klaim sebelumnya, bukan penutup manis.

## Alasan pemilihan varian C (eksplisit)

1. **Paling nempel tema.** Juri menimbang spesifisitas di urutan ke-2 setelah
   vibe: C menamai kebiasaan/file yang hanya codebase ini punya (10 baris,
   tanpa test, tanpa komentar), sementara A dan B memakai adegan yang bisa
   menempel pada codebase satu-file mana pun.
2. **Paling orisinal.** A ("lembur") dan B ("pura-pura sibuk") adalah persona
   program yang umum; C memberi program MOTIF (takut di-review) + adegan
   (kabur dari review) + pengakuan bangga yang rapuh ("perfectly… as long as
   nobody opens the file") — pola yang sama dengan pemenang Router di riset
   (motif + adegan + pengakuan).
3. **Paling berkesan di pandangan pertama.** Punchline C membalik kata
   "perfectly" dalam satu tarikan napas; A dan B punchline-nya butuh
   konteks tambahan (departemen / Q3) untuk terasa lucu.

## Implementasi

- `main.py`: Python stdlib saja, tanpa import sama sekali, tanpa komentar,
  tanpa docstring, tepat 10 baris (sesuai klaim "10-line" di kalimat).
  Deterministik: menulis konstanta string yang sama setiap run.
- Edit ke-2 (genuine, di sesi yang sama): menghapus trailing newline dari
  output — gate menghitung karakter file, jadi `entry.txt` harus berisi
  tepat kalimatnya saja (156 karakter), tanpa byte ekstra.
