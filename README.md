# Pencarian Resep Makanan Berdasarkan Bahan Menggunakan Jaccard Similarity

Proyek Ujian Akhir Semester (UAS) mata kuliah **Kecerdasan Buatan**, Program Studi Teknik
Informatika, Universitas PGRI Madiun.

Sistem menerima daftar bahan yang dimiliki pengguna, lalu mengurutkan resep masakan Indonesia yang
paling mirip dengan daftar bahan tersebut. Kemiripan dihitung dengan **Jaccard Similarity**, lalu
dibandingkan dengan **Dice** dan **Cosine Similarity (biner)**.

---

## 1. Identitas Kelompok

| No | Nama                     | NIM        |
|----|--------------------------|------------|
| 1  | Muhamad Sidik Wahyudi    | 2405101002 |
| 2  | Hearis Yulia Rachma      | 2405101061 |
| 3  | Okky Hendrawan           | 2405101095 |
| 4  | Niva Ultiviola           | 2405101009 |

**Kelompok:** 1
**Kelas:** 5A Teknik Informatika
**Mata Kuliah:** Kecerdasan Buatan
**Topik yang dipilih:** Topik 2: Similarity Measures (Jaccard Similarity)

---

## 2. Informasi Studi Kasus

### Judul proyek

Pencarian Resep Makanan Berdasarkan Bahan Menggunakan Jaccard Similarity

### Latar belakang masalah

Banyak orang membuka kulkas dan mendapati bahan yang tersisa hanya beberapa item: ayam, bawang putih,
cabai, dan kecap. Aplikasi resep pada umumnya bekerja dengan cara sebaliknya: pengguna mencari nama
masakan lebih dulu ("ayam kecap"), baru kemudian melihat bahan yang dibutuhkan. Akibatnya pengguna
harus menebak nama masakan yang bahannya kira-kira tersedia. Cara ini tidak praktis ketika yang
diketahui justru bahan, bukan nama masakan.

Pencarian berbasis teks biasa juga kurang cocok untuk kasus ini. Judul resep "Ayam Kecap" tidak
memuat kata "bawang putih" atau "cabai", padahal kedua bahan itu dipakai. Mencocokkan teks judul akan
melewatkan resep yang sebenarnya relevan. Yang dibandingkan seharusnya adalah **kumpulan bahan**, bukan
teks judul.

### Deskripsi permasalahan

1. Pengguna hanya mengetahui bahan yang tersedia, bukan nama masakan yang ingin dimasak.
2. Resep yang relevan harus ditemukan berdasarkan irisan bahan, bukan kemiripan teks judul.
3. Jumlah bahan setiap resep berbeda, sehingga skor kemiripan harus tetap sebanding antar resep.
4. Perlu ditentukan urutan (ranking) resep agar hasil teratas benar-benar yang paling mungkin dimasak.

### Tujuan pengembangan sistem

1. Membangun program Python yang menerima daftar bahan sebagai query dan menampilkan lima resep teratas.
2. Menghitung tingkat kemiripan bahan query dengan bahan setiap resep menggunakan Jaccard Similarity.
3. Menampilkan nilai kemiripan beserta jumlah bahan yang cocok, agar hasil dapat dipertanggungjawabkan.
4. Menunjukkan proses perhitungan manual satu pasangan query–resep sebagai bukti kebenaran program.
5. Membandingkan hasil Jaccard dengan Dice dan Cosine Similarity untuk melihat pengaruh rumus terhadap urutan.

### Manfaat sistem

- Membantu memilih masakan berdasarkan bahan yang benar-benar tersedia, sehingga mengurangi bahan terbuang.
- Memberi urutan saran yang transparan: pengguna bisa melihat bahan mana saja yang sudah cocok.
- Menjadi contoh penerapan similarity measure pada data himpunan (set), bukan hanya pada data angka.

### Batasan masalah

1. Dataset berisi 30 resep masakan Indonesia yang kami susun sendiri, bukan kumpulan resep skala besar.
2. Kemiripan hanya dihitung dari **keberadaan** bahan, bukan jumlah/ukuran (mis. "2 siung bawang putih").
3. Resep yang bahannya tidak beririsan sama sekali memperoleh skor 0 dan tidak masuk lima teratas.
4. Normalisasi sinonim terbatas pada 14 aturan yang kami daftarkan manual (lihat `src/preprocessing.py`).
5. Program berjalan di terminal (command line), belum berbasis antarmuka grafis.

### Alasan pemilihan metode

Jaccard Similarity dipilih karena data yang dihadapi berbentuk himpunan bahan, dan Jaccard memang
dirancang untuk membandingkan dua himpunan. Rumusnya sederhana (irisan dibagi gabungan), dapat dihitung
manual dengan mudah, dan nilainya langsung bermakna: 0 berarti tidak ada bahan yang sama, 1 berarti
seluruh bahan sama. Dengan rumus sesederhana itu, hasil program dapat kami periksa sendiri tanpa harus
mempercayai library, sehingga kesalahan logika lebih mudah ditemukan.

---

## 3. Dataset

### Sumber dataset

Dataset dibuat sendiri untuk kebutuhan simulasi (`dataset/data.csv`), disusun dari resep masakan
Indonesia yang umum dikenal (ayam kecap, soto ayam, rendang, gulai ikan, gado-gado, dan sebagainya).
Ketentuan tugas mengizinkan dataset buatan sendiri selama relevan dan representatif; sumbernya
dicantumkan di sini dan di `dataset/README.md`.

### Deskripsi dataset

| Aspek                        | Nilai                                                            |
|------------------------------|------------------------------------------------------------------|
| Jumlah resep                 | 30                                                               |
| Jumlah kategori masakan      | 10 (Ayam, Daging, Ikan, Sayur, Tahu Tempe, Nasi, Mie, Sambal, Dessert, Sup) |
| Jumlah bahan unik            | 43 (setelah normalisasi sinonim)                                  |
| Total pasangan resep–bahan   | 188                                                              |
| Rata-rata bahan per resep    | 6,27 bahan                                                       |
| Bahan terbanyak              | Soto Ayam (9 bahan)                                              |
| Bahan tersedikit             | 5 resep dengan 4 bahan: Tahu Goreng, Bakso Sapi, Bubur Kacang Hijau, Pisang Goreng, Kolak Pisang |
| Bahan paling sering muncul   | bawang putih (22 resep), bawang merah (21), garam (16), cabai (13), kecap (9), minyak (9), gula (9), ayam (7) |

Sebaran kategori tidak merata (Ayam 6, Sayur 6, Tahu Tempe 4, Daging 3, Ikan 3, Dessert 3, Sambal 2,
Nasi 1, Mie 1, Sup 1). Ketidakseimbangan ini tidak mengganggu perhitungan, karena Jaccard membandingkan
satu resep dengan satu query, bukan membandingkan kelas.

### Atribut dan struktur data

| Kolom       | Tipe data | Keterangan                                                        |
|-------------|-----------|-------------------------------------------------------------------|
| `id`        | integer   | Nomor urut resep.                                                 |
| `nama_resep`| string    | Nama masakan, dipakai sebagai label hasil pencarian.              |
| `kategori`  | string    | Kelompok masakan; hanya informasi tambahan, tidak dipakai menghitung skor. |
| `bahan`     | string    | Daftar bahan, dipisah titik koma (`;`). Satu sel = satu himpunan bahan. |

Bahan dipisah titik koma, bukan koma, karena banyak nama bahan terdiri dari dua kata ("bawang putih",
"kecap manis", "daun jeruk"). Dengan pemisah titik koma, setiap nama bahan tetap menjadi satu token utuh.

### Contoh isi dataset

```csv
id,nama_resep,kategori,bahan
1,Ayam Kecap,Ayam,ayam;bawang merah;bawang putih;cabai;kecap;gula;garam;minyak
2,Ayam Goreng Lengkuas,Ayam,ayam;bawang merah;bawang putih;lengkuas;garam;minyak
3,Ayam Bakar Kecap,Ayam,ayam;kecap;bawang merah;bawang putih;gula;jeruk nipis
4,Soto Ayam,Ayam,ayam;bawang merah;bawang putih;kunyit;serai;daun jeruk;kol;telur;soun
5,Opor Ayam,Ayam,ayam;santan;bawang merah;bawang putih;lengkuas;daun salam;gula;garam
```

### Target kelas

Tidak ada target kelas. Proyek ini bukan klasifikasi, melainkan pencarian kemiripan (similarity
measure) tanpa pelabelan, sehingga akurasi/confusion matrix tidak dipakai.

---

## 4. Deskripsi Metode

### Penjelasan metode

Jaccard Similarity (dikenal juga sebagai Jaccard index atau koefisien Jaccard) mengukur kemiripan dua
himpunan dengan membandingkan **irisan** (anggota yang ada di kedua himpunan) terhadap **gabungan**
(seluruh anggota dari kedua himpunan). Nilainya selalu berada di antara 0 dan 1.

### Rumus utama

```
            |A ∩ B|              jumlah bahan yang ada di query DAN di resep
J(A, B) = ───────────  =  ─────────────────────────────────────────────────────
            |A ∪ B|              jumlah bahan yang ada di query ATAU di resep (tanpa dobel)
```

Sebagai pembanding dipakai dua rumus lain yang juga bekerja pada himpunan:

```
            2 |A ∩ B|                |A ∩ B|
Dice(A,B) = ───────────     Cosine(A,B) = ───────────────────────
            |A| + |B|                     √(|A| × |B|)
```

Perbedaan penyebut itulah yang membuat skor berbeda: penyebut Jaccard (gabungan) paling besar,
sehingga Jaccard selalu memberi skor paling kecil, diikuti Dice, lalu Cosine.

### Gambaran proses kerja sistem

```
Data resep (CSV)  →  Preprocessing  →  Himpunan bahan per resep
                                              │
Query bahan pengguna  →  Preprocessing  →  Himpunan bahan query
                                              │
                                    Hitung Jaccard (dan Dice/Cosine)
                                              │
                              Urutkan skor menurun, ambil Top-5
                                              │
                    Tampilkan tabel + simpan CSV + gambar visualisasi
```

### Alur preprocessing dan pemrosesan data

1. **Membaca CSV**: setiap baris menjadi satu dictionary `{id, nama_resep, kategori, bahan}`.
2. **Memecah bahan**: kolom `bahan` dipecah dengan pemisah `;` menjadi daftar bahan.
3. **Normalisasi huruf**: semua bahan diubah ke huruf kecil dan spasinya dirapikan.
4. **Normalisasi sinonim**: 14 aturan pengganti, misalnya `cabe`/`cabai rawit` → `cabai`,
   `gula pasir` → `gula`, `gula jawa` → `gula aren`, `minyak goreng` → `minyak`, `kecap manis` → `kecap`,
   `telor` → `telur`, `daging` → `daging sapi`, `santan kelapa` → `santan`.
5. **Membentuk himpunan**: hasil akhir tiap resep disimpan sebagai `set`, sehingga bahan dobel otomatis hilang.
6. **Query diperlakukan sama**: bahan yang diketik pengguna melewati langkah 2–5 yang identik.
7. **Menghitung skor**: Jaccard dihitung untuk setiap resep, lalu diurutkan menurun. Jika skor sama,
   resep dengan jumlah bahan cocok lebih banyak diletakkan lebih dulu; jika masih sama, diurutkan
   berdasarkan nama resep agar hasil selalu konsisten.
8. **Menyimpan hasil**: tabel hasil, tabel perbandingan metode, matriks kemiripan, dan gambar
   disimpan ke folder `results/`.

### Asumsi dan batasan metode

1. Semua bahan dianggap sama penting; "garam" dinilai setara dengan "ikan".
2. Jumlah bahan diabaikan. Resep 4 bahan yang seluruhnya cocok mendapat skor 1,0, sama dengan resep
   8 bahan yang seluruhnya cocok, padahal yang kedua lebih banyak memakai bahan pengguna.
3. Bahan yang sangat umum (bawang putih, bawang merah, garam) membuat hampir semua resep memperoleh
   skor kecil tetapi bukan nol.
4. Kualitas hasil sangat bergantung pada penulisan bahan. Tanpa normalisasi sinonim, "cabe" dan "cabai"
   akan dianggap dua bahan berbeda.
5. Program tidak memeriksa apakah bahan lain pada resep tersedia; ia hanya mengukur kemiripan.

---

## 5. Kebutuhan Perangkat Lunak

### Versi Python

- Diuji pada **Python 3.14.5** (Windows 11).
- Minimal **Python 3.8**; kode hanya memakai fitur standar (`csv`, `os`, `sys`, f-string).

### Library dan dependensi

| Library      | Versi diuji | Dipakai untuk                                  |
|--------------|-------------|------------------------------------------------|
| `matplotlib` | 3.11.2      | Grafik batang Top-5 dan heatmap matriks kemiripan |
| `csv`, `os`, `sys` | bawaan Python | Membaca dataset, menulis CSV, mengatur path |

Tidak ada library similarity yang dipakai; rumus Jaccard, Dice, dan Cosine ditulis sendiri agar
proses perhitungannya terlihat.

### Petunjuk instalasi

```bash
# 1. (opsional) buat virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

# 2. pasang dependensi
pip install -r requirements.txt
```

---

## 6. Cara Menjalankan Program

### Struktur repository

```
uas-kelompok-01/
├── README.md
├── requirements.txt
├── dataset/
│   ├── data.csv                 # 30 resep, kolom id;nama_resep;kategori;bahan
│   └── README.md                # keterangan sumber dan struktur dataset
├── src/
│   ├── main.py                  # program utama: 3 skenario, statistik, contoh manual
│   ├── preprocessing.py         # baca CSV, pecah bahan, normalisasi sinonim
│   ├── model.py                 # jaccard(), dice(), cosine_biner(), cari(), detail_perhitungan()
│   └── evaluation.py            # tabel hasil, simpan CSV, grafik batang, heatmap
├── results/
│   ├── hasil-pengujian.csv      # Top-5 tiap skenario + skor, bahan cocok, rasio
│   ├── perbandingan-metode.csv  # skor Jaccard vs Dice vs Cosine (15 baris)
│   ├── matriks-similarity.csv   # skor 3 query × 30 resep
│   ├── visualisasi.png          # grafik batang Top-5 per skenario
│   ├── matriks-similarity.png   # heatmap resep × query
│   └── alur-sistem.png          # diagram alur kerja sistem
├── docs/
│   └── Laporan-UAS-Kelompok1.docx   # laporan lengkap (21 halaman) versi Word
└── screenshots/
    ├── eksekusi-1.png           # eksekusi penuh: statistik + 3 skenario + contoh manual
    ├── eksekusi-2.png           # eksekusi: hasil Skenario 3, perhitungan manual, file tersimpan
    └── eksekusi-3.png           # mode interaktif dengan query ketikan pengguna
```

Catatan: contoh struktur pada ketentuan tugas memuat `hasil-prediksi.csv` dan `confusion-matrix.csv`.
Kedua berkas itu khusus proyek **klasifikasi**, sedangkan proyek ini similarity measure tanpa kelas.
Sebagai gantinya kami menyertakan `perbandingan-metode.csv` dan `matriks-similarity.csv`.

### Langkah menjalankan

1. Masuk ke folder proyek.

   ```bash
   cd uas-kelompok-01
   ```

2. Pasang dependensi (sekali saja).

   ```bash
   pip install -r requirements.txt
   ```

3. Jalankan program utama (menjalankan tiga skenario pengujian sekaligus).

   ```bash
   python src/main.py
   ```

   Jika perintah `python` menunjuk versi lain, pakai path lengkap, misalnya:
   `"C:\Python314\python.exe" src/main.py`

4. Jalankan mode interaktif (query bebas ketikan pengguna).

   ```bash
   python src/main.py --interaktif
   ```

5. Periksa hasil di folder `results/`. Setiap kali program dijalankan, seluruh berkas hasil ditulis ulang.

### Contoh input atau query

Tiga query yang dipakai pada pengujian:

```
ayam, bawang putih, cabai, kecap
ayam, bawang putih, cabai, kecap, gula
ikan, santan, kunyit, serai, daun jeruk
```

Pada mode interaktif, pengguna mengetik bahan dipisah koma. Contoh sesi:

```
Bahan> tempe, tahu, kecap

======================================================================
Skenario: Query pengguna
Query mentah  : tempe, tahu, kecap
Bahan query   : kecap, tahu, tempe
----------------------------------------------------------------------
1. Oseng Tempe (Tahu Tempe) | skor=0.2857 | cocok=2 | rasio=67%
   bahan cocok : kecap, tempe
2. Tempe Bacem (Tahu Tempe) | skor=0.2857 | cocok=2 | rasio=67%
   bahan cocok : kecap, tempe
3. Gado-Gado (Sayur) | skor=0.2500 | cocok=2 | rasio=67%
   bahan cocok : tahu, tempe
4. Tahu Goreng (Tahu Tempe) | skor=0.1667 | cocok=1 | rasio=33%
   bahan cocok : tahu
5. Ayam Bakar Kecap (Ayam) | skor=0.1250 | cocok=1 | rasio=33%
   bahan cocok : kecap
======================================================================
```

Pengguna mengetik `keluar` untuk mengakhiri mode interaktif.

---

## 7. Hasil dan Pengujian

### Contoh keluaran program

```
Dataset dimuat: 30 resep.
Kamus sinonim: 14 aturan.

STATISTIK DATASET
Jumlah resep          : 30
Jumlah bahan unik     : 43
Total pasangan bahan  : 188
Rata-rata bahan/resep : 6.27
Distribusi kategori   : {'Ayam': 6, 'Sayur': 6, 'Tahu Tempe': 4, ...}

======================================================================
Skenario: Skenario 1 - Bahan umum dapur
Query mentah  : ayam, bawang putih, cabai, kecap
Bahan query   : ayam, bawang putih, cabai, kecap
----------------------------------------------------------------------
1. Ayam Kecap (Ayam) | skor=0.5000 | cocok=4 | rasio=100%
   bahan cocok : ayam, bawang putih, cabai, kecap
...
```

### Contoh perhitungan manual

Query Skenario 1 dibandingkan dengan resep **Ayam Kecap**:

- Himpunan query **A** = {ayam, bawang putih, cabai, kecap} → |A| = 4
- Himpunan resep **B** = {ayam, bawang merah, bawang putih, cabai, garam, gula, kecap, minyak} → |B| = 8
- Irisan **A ∩ B** = {ayam, bawang putih, cabai, kecap} → |A ∩ B| = 4
- Gabungan **A ∪ B** = {ayam, bawang merah, bawang putih, cabai, garam, gula, kecap, minyak} → |A ∪ B| = 8

| Komponen              | Isi                                                              | Jumlah |
|-----------------------|------------------------------------------------------------------|--------|
| A (bahan query)       | ayam, bawang putih, cabai, kecap                                 | 4      |
| B (bahan resep)       | ayam, bawang merah, bawang putih, cabai, garam, gula, kecap, minyak | 8   |
| A ∩ B (bahan sama)    | ayam, bawang putih, cabai, kecap                                 | 4      |
| A ∪ B (semua bahan)   | ayam, bawang merah, bawang putih, cabai, garam, gula, kecap, minyak | 8   |

```
Jaccard = |A ∩ B| / |A ∪ B| = 4 / 8 = 0,5000
Dice    = 2 × 4 / (4 + 8)   = 8 / 12 = 0,6667
Cosine  = 4 / √(4 × 8)      = 4 / 5,6569 = 0,7071
```

Angka ini sama dengan keluaran program (`skor=0.5000`), sehingga rumus pada program terbukti benar.

### Skenario 1: bahan umum dapur (`ayam, bawang putih, cabai, kecap`)

| Peringkat | Resep            | Kategori   | Jaccard | Bahan cocok | Rasio terpenuhi |
|-----------|------------------|------------|---------|-------------|-----------------|
| 1         | Ayam Kecap       | Ayam       | 0,5000  | 4           | 100%            |
| 2         | Ayam Bakar Kecap | Ayam       | 0,4286  | 3           | 75%             |
| 3         | Oseng Tempe      | Tahu Tempe | 0,4286  | 3           | 75%             |
| 4         | Sate Ayam        | Ayam       | 0,4286  | 3           | 75%             |
| 5         | Sambal Bawang    | Sambal     | 0,2857  | 2           | 50%             |

### Skenario 2: menambah bahan `gula` (`ayam, bawang putih, cabai, kecap, gula`)

| Peringkat | Resep            | Kategori   | Jaccard | Bahan cocok | Rasio terpenuhi |
|-----------|------------------|------------|---------|-------------|-----------------|
| 1         | Ayam Kecap       | Ayam       | 0,6250  | 5           | 100%            |
| 2         | Ayam Bakar Kecap | Ayam       | 0,5714  | 4           | 80%             |
| 3         | Oseng Tempe      | Tahu Tempe | 0,5714  | 4           | 80%             |
| 4         | Sate Ayam        | Ayam       | 0,5714  | 4           | 80%             |
| 5         | Ikan Bakar Kecap | Ikan       | 0,3750  | 3           | 60%             |

### Skenario 3: olahan ikan berkuah (`ikan, santan, kunyit, serai, daun jeruk`)

| Peringkat | Resep              | Kategori | Jaccard | Bahan cocok | Rasio terpenuhi |
|-----------|--------------------|----------|---------|-------------|-----------------|
| 1         | Gulai Ikan         | Ikan     | 0,7143  | 5           | 100%            |
| 2         | Rendang Daging     | Daging   | 0,3000  | 3           | 60%             |
| 3         | Soto Ayam          | Ayam     | 0,2727  | 3           | 60%             |
| 4         | Pepes Ikan         | Ikan     | 0,2000  | 2           | 40%             |
| 5         | Bubur Kacang Hijau | Dessert  | 0,1250  | 1           | 20%             |

Data lengkap: `results/hasil-pengujian.csv`. Perbandingan tiga metode: `results/perbandingan-metode.csv`.
Matriks 3 query × 30 resep: `results/matriks-similarity.csv` dan `results/matriks-similarity.png`.

### Perbandingan Jaccard, Dice, dan Cosine

| Skenario | Resep teratas        | Jaccard | Dice   | Cosine |
|----------|----------------------|---------|--------|--------|
| 1        | Ayam Kecap           | 0,5000  | 0,6667 | 0,7071 |
| 1        | Ayam Bakar Kecap     | 0,4286  | 0,6000 | 0,6124 |
| 1        | Sambal Bawang        | 0,2857  | 0,4444 | 0,4472 |
| 2        | Ayam Kecap           | 0,6250  | 0,7692 | 0,7906 |
| 2        | Ayam Bakar Kecap     | 0,5714  | 0,7273 | 0,7303 |
| 3        | Gulai Ikan           | 0,7143  | 0,8333 | 0,8452 |
| 3        | Pepes Ikan           | 0,2000  | 0,3333 | 0,3381 |

(Cuplikan 7 baris dari 15 baris pada `results/perbandingan-metode.csv`.)

### Visualisasi

- `results/visualisasi.png`: grafik batang lima resep teratas pada tiga skenario.
- `results/matriks-similarity.png`: heatmap 30 resep × 3 query; makin gelap, makin mirip.
- `results/alur-sistem.png`: diagram alur kerja sistem.

### Analisis hasil

**Skenario 1.** Bahan query (ayam, bawang putih, cabai, kecap) cukup umum, sehingga 5 dari 30 resep
memperoleh skor di atas 0. Ayam Kecap menempati peringkat pertama dengan skor 0,5000 karena seluruh
bahannya terpakai dan resep itu tidak memuat banyak bahan tambahan. Tiga resep berikutnya seri di
0,4286 karena sama-sama beririsan pada 3 bahan; urutannya ditentukan oleh aturan pengurutan seri pada
program, bukan oleh besaran skor.

**Skenario 2.** Penambahan bahan `gula` menaikkan semua skor teratas (Ayam Kecap 0,5000 → 0,6250),
karena `gula` memang ada pada resep-resep berbumbu manis. Efek sampingnya, resep yang bahan manisnya
sedikit mulai masuk lima teratas; Ikan Bakar Kecap muncul di peringkat 5 menggantikan Sambal Bawang.

**Skenario 3.** Query yang lebih spesifik (ikan, santan, kunyit, serai, daun jeruk) menghasilkan
pemisahan yang jauh lebih tegas: peringkat pertama 0,7143 sementara peringkat kedua 0,3000. Selisih
0,41 ini memperlihatkan bahwa Jaccard sangat berguna ketika bahan query bersifat khas. Namun muncul
kelemahan metode: Rendang Daging (0,3000) berada di atas Pepes Ikan (0,2000) walaupun pengguna mengetik
"ikan", karena tiga bahan bumbunya (santan, serai, daun jeruk) beririsan. Jaccard tidak tahu bahwa
"ikan" adalah bahan utama sedangkan "serai" hanya bumbu.

**Kesesuaian dengan tujuan.** Hasil sudah sesuai tujuan: untuk setiap skenario, resep yang paling
masuk akal secara dapur berada di peringkat pertama (Ayam Kecap, Ayam Kecap, Gulai Ikan), dan nilai
program sama dengan hitungan manual (0,5000). Rasio terpenuhi 100% pada ketiga peringkat pertama,
artinya seluruh bahan pengguna terpakai oleh resep tersebut. Inilah informasi yang paling dicari
pengguna, dan Jaccard saja tidak menampilkannya (sebab itu kolomnya kami tambahkan).

**Perbandingan metode.** Urutan peringkat pada ketiga skenario **identik** untuk Jaccard, Dice, dan
Cosine; yang berubah hanya besar skornya, dengan pola tetap `Cosine ≥ Dice ≥ Jaccard`. Penyebabnya,
penyebut Jaccard (|A ∪ B|) selalu paling besar, sedangkan penyebut Dice (|A|+|B|) dan Cosine
(√(|A|·|B|)) lebih kecil. Artinya untuk kebutuhan *ranking* sederhana, ketiga metode memberi hasil
yang sama; pemilihan metode lebih berpengaruh pada angka yang dilaporkan daripada pada urutan hasil.

### Screenshot hasil eksekusi

| Berkas                     | Isi                                                             |
|----------------------------|-----------------------------------------------------------------|
| `screenshots/eksekusi-1.png` | Eksekusi `python src/main.py`: statistik dataset, tiga skenario, contoh perhitungan manual |
| `screenshots/eksekusi-2.png` | Bagian akhir eksekusi: hasil Skenario 3, contoh manual (0,5000 / 0,6667 / 0,7071), daftar berkas hasil |
| `screenshots/eksekusi-3.png` | Mode `--interaktif` dengan query `tempe, tahu, kecap` dan lima resep teratas |

---

## 8. Kesimpulan

### Ringkasan hasil

Kami membangun program Python yang mencari resep masakan berdasarkan bahan menggunakan Jaccard
Similarity pada 30 resep (43 bahan unik, 188 pasangan resep–bahan). Untuk setiap query, program
mengurutkan resep berdasarkan irisan bahan dan menampilkan skor, jumlah bahan cocok, serta rasio bahan
terpenuhi. Tiga skenario pengujian menghasilkan peringkat pertama yang konsisten: Ayam Kecap (0,5000),
Ayam Kecap (0,6250), dan Gulai Ikan (0,7143).

### Kesesuaian hasil dengan tujuan

Tujuan tercapai. Resep yang paling sesuai dengan bahan pengguna selalu berada di peringkat pertama,
nilai program dapat dibuktikan lewat perhitungan manual (4/8 = 0,5000), dan perbandingan dengan Dice
serta Cosine menunjukkan urutan peringkat yang sama. Artinya hasil program tidak bergantung pada
pilihan rumus, melainkan pada irisan bahan yang memang menjadi dasar pencarian.

### Kelebihan metode

1. Rumus sederhana dan dapat dihitung manual; hasil mudah diperiksa dan dipertanggungjawabkan.
2. Tidak butuh pelatihan model maupun data berlabel, cukup daftar bahan.
3. Nilainya mudah ditafsirkan: 0 = tidak ada bahan sama, 1 = semua bahan sama.
4. Tahan terhadap bahan dobel, karena data disimpan sebagai himpunan.

### Keterbatasan metode

1. Semua bahan dianggap sama penting; bumbu dapat mengalahkan bahan utama (Rendang Daging di atas
   Pepes Ikan pada query "ikan").
2. Jumlah bahan diabaikan, sehingga resep 4 bahan bisa menang atas resep 9 bahan yang lebih memakai
   bahan pengguna.
3. Sangat bergantung pada penulisan bahan; tanpa normalisasi sinonim hasilnya melenceng.
4. Tidak membedakan bahan wajib dan bahan opsional.

### Saran pengembangan

1. Memberi bobot berbeda per bahan (bahan utama > bumbu) sehingga skor lebih mencerminkan peran bahan.
2. Memakai TF-IDF untuk menurunkan bobot bahan yang terlalu umum (bawang putih, garam).
3. Menambah jumlah resep dan memakai dataset publik agar hasil pencarian lebih bervariasi.
4. Membuat antarmuka web sederhana (Flask/Streamlit) agar pengguna dapat mengetik bahan tanpa terminal.
5. Menambahkan pencarian bahan mirip (mis. "ayam" ≈ "daging ayam") dengan pendekatan string similarity.

---

## Referensi

- Jaccard, P. (1901). *Étude comparative de la distribution florale dans une portion des Alpes et des Jura.* Bulletin de la Société Vaudoise des Sciences Naturelles, 37, 547–579.
- Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval.* Cambridge University Press.
- Leskovec, J., Rajaraman, A., & Ullman, J. D. (2020). *Mining of Massive Datasets* (3rd ed.). Cambridge University Press.
- Tan, P.-N., Steinbach, M., & Kumar, V. (2019). *Introduction to Data Mining* (2nd ed.). Pearson.
- Dokumentasi Python: <https://docs.python.org/3/>
- Dokumentasi Matplotlib: <https://matplotlib.org/stable/>
