# Dataset Resep Masakan Indonesia

## Sumber data

Dataset ini **disusun sendiri** oleh Kelompok 1 untuk keperluan simulasi UAS Kecerdasan Buatan,
dengan mengambil daftar bahan dari resep masakan Indonesia yang umum dikenal (ayam kecap, soto ayam,
rendang, gulai ikan, gado-gado, dan sebagainya). Data ditulis manual sebagai CSV, bukan hasil scraping
situs resep, sehingga tidak ada masalah hak cipta dan seluruh isinya dapat diperiksa.

Tidak ada dataset publik yang dipakai. Karena itu dataset disertakan langsung di repository
(`dataset/data.csv`) supaya program dapat dijalankan tanpa mengunduh apa pun.

## Isi berkas

| Berkas     | Keterangan                                            |
|------------|-------------------------------------------------------|
| `data.csv` | 30 resep, 10 kategori, 188 pasangan resep–bahan       |

## Struktur kolom

```
id,nama_resep,kategori,bahan
```

| Kolom        | Tipe    | Contoh                                            | Keterangan |
|--------------|---------|---------------------------------------------------|------------|
| `id`         | integer | `1`                                               | Nomor urut resep, unik. |
| `nama_resep` | string  | `Ayam Kecap`                                      | Nama masakan; menjadi label hasil pencarian. |
| `kategori`   | string  | `Ayam`                                            | Kelompok masakan (10 nilai). Tidak dipakai menghitung skor. |
| `bahan`      | string  | `ayam;bawang merah;bawang putih;cabai;kecap`      | Daftar bahan dipisah titik koma (`;`). |

### Kenapa titik koma, bukan koma?

Banyak nama bahan terdiri dari dua kata ("bawang putih", "daun jeruk", "kecap manis"). Jika memakai
koma, satu bahan akan terpecah menjadi dua token dan perhitungan kemiripan menjadi salah. Titik koma
membuat setiap bahan tetap utuh sebagai satu token.

## Statistik

| Aspek                      | Nilai |
|----------------------------|-------|
| Jumlah resep               | 30 |
| Kategori                   | 10: Ayam (6), Sayur (6), Tahu Tempe (4), Daging (3), Ikan (3), Dessert (3), Sambal (2), Nasi (1), Mie (1), Sup (1) |
| Bahan unik (setelah normalisasi) | 43 |
| Total pasangan resep–bahan | 188 |
| Rata-rata bahan per resep  | 6,27 |
| Bahan terbanyak            | Soto Ayam (9 bahan) |
| Bahan tersedikit           | 5 resep dengan 4 bahan: Tahu Goreng, Bakso Sapi, Bubur Kacang Hijau, Pisang Goreng, Kolak Pisang |

Bahan yang paling sering muncul: bawang putih (22 resep), bawang merah (21), garam (16), cabai (13),
kecap (9), minyak (9), gula (9), ayam (7). Bahan umum ini membuat hampir semua resep memperoleh skor
kecil tetapi bukan nol, yang merupakan sifat wajar untuk Jaccard.

## Normalisasi yang diterapkan program

Program (`src/preprocessing.py`) mengubah isi kolom `bahan` sebelum dihitung:

1. Huruf kecil dan spasi dirapikan.
2. Pencocokan 14 aturan sinonim, antara lain: `cabe`, `cabe merah`, `cabai rawit` → `cabai`;
   `gula pasir` → `gula`; `gula jawa`, `gula merah` → `gula aren`; `minyak goreng` → `minyak`;
   `kecap manis` → `kecap`; `telor` → `telur`; `daging` → `daging sapi`; `santan kelapa` → `santan`;
   `garam halus` → `garam`; `tempe kedelai` → `tempe`.
3. Bahan dobel dihapus karena hasilnya disimpan sebagai `set`.

Karena itu bahan unik pada data mentah bisa lebih banyak daripada 43, karena angka 43 adalah hasil setelah
normalisasi dan penggabungan duplikat.

## Cara menambah data

Tambahkan satu baris baru di akhir `data.csv` dengan `id` berikutnya, lalu pisahkan bahan dengan `;`.
Tidak perlu mengubah kode: program membaca seluruh baris pada saat dijalankan, dan statistik
(jumlah resep, bahan unik, rata-rata) ikut menyesuaikan otomatis.

```csv
31,Mie Goreng Jawa,Mie,mie;bawang putih;bawang merah;kecap;telur;kol;minyak;garam
```

Setelah menambah data, jalankan ulang `python src/main.py` agar seluruh berkas di `results/`
(gambar dan CSV) diperbarui.

## Catatan keterbatasan

- Jumlah/ukuran bahan tidak dicatat ("2 siung bawang putih" hanya menjadi `bawang putih`), karena
  Jaccard bekerja pada keberadaan anggota himpunan.
- Bahan opsional dan bahan wajib tidak dibedakan. Ini sumber utama kesalahan peringkat yang dibahas
  pada bagian analisis README utama (Rendang Daging di atas Pepes Ikan untuk query "ikan").
- Data berskala kecil (30 resep). Cukup untuk menunjukkan cara kerja metode, belum untuk dipakai
  sebagai aplikasi resep sesungguhnya.
