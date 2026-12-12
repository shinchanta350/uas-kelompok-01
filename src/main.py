#!/usr/bin/env python3
"""Program utama: pencarian resep berdasarkan bahan dengan Jaccard Similarity."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from preprocessing import muat_data, muat_query, SINONIM
from model import cari, jaccard, detail_perhitungan
from evaluation import (
    tabel_hasil,
    tabel_perbandingan,
    simpan_csv,
    grafik_top5,
    grafik_heatmap,
)


def cetak_hasil(skenario, teks_query, query, hasil):
    print("\n" + "=" * 70)
    print(f"Skenario: {skenario}")
    print(f"Query mentah  : {teks_query}")
    print(f"Bahan query   : {', '.join(sorted(query))}")
    print("-" * 70)
    if not hasil:
        print("Tidak ada resep dengan skor > 0.")
        return
    for i, item in enumerate(hasil, start=1):
        print(
            f"{i}. {item['nama_resep']} ({item['kategori']}) | "
            f"skor={item['skor']:.4f} | cocok={item['jumlah_cocok']} | "
            f"rasio={item['rasio_terpenuhi']:.0%}"
        )
        print(f"   bahan cocok : {', '.join(item['bahan_cocok'])}")
    print("=" * 70)


def mode_interaktif(data):
    """Mode query bebas: pengguna mengetik bahan, dipisah koma."""
    print("\nMode interaktif. Ketik bahan dipisah koma, contoh: ayam, kecap, cabai")
    print("Ketik 'keluar' untuk berhenti.")
    while True:
        try:
            teks = input("\nBahan> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not teks or teks.lower() in {"keluar", "exit", "quit"}:
            break
        query = muat_query(teks)
        cetak_hasil("Query pengguna", teks, query, cari(query, data, top_n=5))


def main():
    if "--interaktif" in sys.argv:
        data = muat_data(os.path.join(ROOT, "dataset", "data.csv"))
        mode_interaktif(data)
        return
    data_path = os.path.join(ROOT, "dataset", "data.csv")
    data = muat_data(data_path)
    print(f"Dataset dimuat: {len(data)} resep.")
    print(f"Kamus sinonim: {len(SINONIM)} aturan.")

    # --- tiga skenario pengujian ---
    mentah = [
        "ayam, bawang putih, cabai, kecap",
        "ayam, bawang putih, cabai, kecap, gula",
        "ikan, santan, kunyit, serai, daun jeruk",
    ]
    tes = [
        ("Skenario 1 - Bahan umum dapur", muat_query(mentah[0])),
        ("Skenario 2 - Menambah bahan gula", muat_query(mentah[1])),
        ("Skenario 3 - Olahan ikan berkuah", muat_query(mentah[2])),
    ]

    # --- statistik dataset (dipakai pada bab dataset) ---
    semua_bahan = set().union(*(d["bahan_set"] for d in data))
    total_bahan = sum(len(d["bahan_set"]) for d in data)
    print(f"\nSTATISTIK DATASET")
    print(f"Jumlah resep          : {len(data)}")
    print(f"Jumlah bahan unik     : {len(semua_bahan)}")
    print(f"Total pasangan bahan  : {total_bahan}")
    print(f"Rata-rata bahan/resep : {total_bahan / len(data):.2f}")
    kategori = {}
    for d in data:
        kategori[d["kategori"]] = kategori.get(d["kategori"], 0) + 1
    print(f"Distribusi kategori   : {kategori}")
    print(f"Bahan paling sering   : {', '.join(f'{b}({sum(b in d['bahan_set'] for d in data)})' for b in sorted(semua_bahan, key=lambda x: -sum(x in d['bahan_set'] for d in data))[:8])}")

    semua_hasil = []
    semua_tabel = []
    for (nama, query), teks in zip(tes, mentah):
        hasil = cari(query, data, top_n=5)
        semua_hasil.append(hasil)
        semua_tabel.extend(tabel_hasil(nama, hasil))
        cetak_hasil(nama, teks, query, hasil)

    # --- contoh perhitungan manual ---
    print("\n" + "#" * 70)
    print("CONTOH PERHITUNGAN MANUAL (pasangan tunggal)")
    print("#" * 70)
    contoh_query = muat_query("ayam, bawang putih, cabai, kecap")
    contoh_resep = [d for d in data if d["nama_resep"] == "Ayam Kecap"][0]
    det = detail_perhitungan(contoh_query, contoh_resep["bahan_set"])
    print("Query          :", ", ".join(sorted(contoh_query)))
    print("Resep          : Ayam Kecap")
    print("Bahan resep    :", ", ".join(sorted(contoh_resep["bahan_set"])))
    print(f"Irisan (A n B) : {det['irisan']} -> |A n B| = {det['n_irisan']}")
    print(f"Gabungan (A u B): {det['gabungan']} -> |A u B| = {det['n_gabungan']}")
    print(f"Jaccard = {det['n_irisan']} / {det['n_gabungan']} = {det['n_irisan'] / det['n_gabungan']:.4f}")
    j = det["n_irisan"] / det["n_gabungan"]
    d = (2 * det["n_irisan"]) / (det["n_query"] + det["n_resep"]) if (det["n_query"] + det["n_resep"]) else 0
    c = det["n_irisan"] / ((det["n_query"] * det["n_resep"]) ** 0.5) if det["n_query"] * det["n_resep"] else 0
    print(f"Dice    = 2x{det['n_irisan']} / ({det['n_query']} + {det['n_resep']}) = {d:.4f}")
    print(f"Cosine  = {det['n_irisan']} / akar({det['n_query']} x {det['n_resep']}) = {c:.4f}")

    # --- simpan CSV ---
    out_dir = os.path.join(ROOT, "results")
    os.makedirs(out_dir, exist_ok=True)
    simpan_csv(
        semua_tabel,
        os.path.join(out_dir, "hasil-pengujian.csv"),
        ["skenario", "peringkat", "nama_resep", "kategori", "jaccard", "jumlah_cocok", "rasio_terpenuhi", "bahan_cocok"],
    )

    # perbandingan metode (Jaccard, Dice, Cosine)
    perbandingan = []
    for (nama, query) in tes:
        perbandingan.extend(tabel_perbandingan(nama, query, data))
    simpan_csv(
        perbandingan,
        os.path.join(out_dir, "perbandingan-metode.csv"),
        ["skenario", "nama_resep", "jaccard", "dice", "cosine"],
    )

    # matriks similarity 30x30 (Jaccard)
    matriks = [["bahan_query \\ resep"] + [d["nama_resep"] for d in data]]
    for (nama, query) in tes:
        baris = [nama]
        for d in data:
            baris.append(round(jaccard(query, d["bahan_set"]), 4))
        matriks.append(baris)
    simpan_csv(
        [{"kolom": m[0], **{matriks[0][i + 1]: m[i + 1] for i in range(len(data))}} for m in matriks[1:]],
        os.path.join(out_dir, "matriks-similarity.csv"),
        ["kolom"] + [d["nama_resep"] for d in data],
    )

    # visualisasi
    grafik_top5([cari(q, data, top_n=5) for _, q in tes], [t[0] for t in tes], os.path.join(out_dir, "visualisasi.png"))
    grafik_heatmap([q for _, q in tes], data, os.path.join(out_dir, "matriks-similarity.png"))

    print(f"\nHasil disimpan ke folder: {out_dir}")
    print("File: hasil-pengujian.csv, perbandingan-metode.csv, matriks-similarity.csv, visualisasi.png, matriks-similarity.png")


if __name__ == "__main__":
    main()
