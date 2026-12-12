"""Penyusunan tabel hasil, penyimpanan CSV, dan visualisasi."""

import csv
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from model import jaccard, dice, cosine_biner


def tabel_hasil(skenario, hasil):
    """Rakit baris tabel untuk satu skenario pencarian."""
    baris = []
    for peringkat, item in enumerate(hasil, start=1):
        baris.append(
            {
                "skenario": skenario,
                "peringkat": peringkat,
                "nama_resep": item["nama_resep"],
                "kategori": item["kategori"],
                "jaccard": round(item["skor"], 4),
                "jumlah_cocok": item["jumlah_cocok"],
                "rasio_terpenuhi": round(item["rasio_terpenuhi"], 4),
                "bahan_cocok": ", ".join(item["bahan_cocok"]),
            }
        )
    return baris


def tabel_perbandingan(skenario, query, data, top_n=5):
    """Bandingkan Jaccard, Dice, dan Cosine biner pada Top-N Jaccard."""
    hasil = []
    for resep in data:
        j = jaccard(query, resep["bahan_set"])
        if j <= 0:
            continue
        hasil.append(
            {
                "skenario": skenario,
                "nama_resep": resep["nama_resep"],
                "jaccard": round(j, 4),
                "dice": round(dice(query, resep["bahan_set"]), 4),
                "cosine": round(cosine_biner(query, resep["bahan_set"]), 4),
                "_j": j,
                "_cocok": len(query & resep["bahan_set"]),
            }
        )
    hasil.sort(key=lambda r: (-r["_j"], -r["_cocok"], r["nama_resep"]))
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in hasil[:top_n]]


def simpan_csv(baris, path, kolom):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as berkas:
        penulis = csv.DictWriter(berkas, fieldnames=kolom)
        penulis.writeheader()
        for b in baris:
            penulis.writerow({k: b[k] for k in kolom})


def grafik_top5(semua_hasil, skenario_list, path):
    """Tiga panel bar chart: skor Jaccard Top-5 tiap skenario."""
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2))
    for ax, skenario, hasil in zip(axes, skenario_list, semua_hasil):
        nama = [h["nama_resep"] for h in hasil][::-1]
        skor = [h["skor"] for h in hasil][::-1]
        ax.barh(nama, skor, color="#3b6ea5")
        ax.set_xlim(0, 1)
        ax.set_title(skenario, fontsize=9)
        ax.set_xlabel("Skor Jaccard", fontsize=8)
        ax.tick_params(labelsize=8)
        for i, v in enumerate(skor):
            ax.text(v + 0.01, i, f"{v:.3f}", va="center", fontsize=7)
    fig.suptitle("Hasil Pencarian Resep - Top 5 per Skenario", fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def grafik_heatmap(query_list, data, path):
    """Heatmap skor Jaccard query x seluruh resep (resep pada sumbu vertikal)."""
    matriks = [[jaccard(q, d["bahan_set"]) for d in data] for q in query_list]
    transpos = list(zip(*matriks))
    fig, ax = plt.subplots(figsize=(7.2, 9.0))
    im = ax.imshow(transpos, cmap="YlGnBu", vmin=0, vmax=1, aspect="auto")
    ax.set_yticks(range(len(data)))
    ax.set_yticklabels([d["nama_resep"] for d in data], fontsize=8)
    ax.set_xticks(range(len(query_list)))
    ax.set_xticklabels([f"Q{i}" for i in range(1, len(query_list) + 1)], fontsize=9)
    ax.set_title("Matriks Kemiripan Jaccard: Resep x Query", fontsize=10)
    fig.colorbar(im, ax=ax, label="Skor Jaccard")
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
