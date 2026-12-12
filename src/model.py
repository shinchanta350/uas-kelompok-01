"""Metode pengukuran kemiripan himpunan bahan."""

import math


def jaccard(a, b):
    """Jaccard = |A n B| / |A u B|."""
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def dice(a, b):
    """Dice = 2|A n B| / (|A| + |B|)."""
    if not a or not b:
        return 0.0
    return 2 * len(a & b) / (len(a) + len(b))


def cosine_biner(a, b):
    """Cosine pada vektor biner = |A n B| / akar(|A| x |B|)."""
    if not a or not b:
        return 0.0
    return len(a & b) / math.sqrt(len(a) * len(b))


METRIK = {"jaccard": jaccard, "dice": dice, "cosine": cosine_biner}


def cari(query, data, metrik=jaccard, top_n=5):
    """Hitung kemiripan query dengan semua resep, kembalikan Top-N terurut."""
    hasil = []
    for resep in data:
        skor = metrik(query, resep["bahan_set"])
        if skor <= 0:
            continue
        cocok = query & resep["bahan_set"]
        hasil.append(
            {
                "id": resep["id"],
                "nama_resep": resep["nama_resep"],
                "kategori": resep["kategori"],
                "skor": skor,
                "jumlah_cocok": len(cocok),
                "bahan_cocok": sorted(cocok),
                "rasio_terpenuhi": len(cocok) / len(query),
            }
        )
    # urutkan: skor tertinggi, lalu jumlah bahan cocok terbanyak, lalu nama
    hasil.sort(key=lambda r: (-r["skor"], -r["jumlah_cocok"], r["nama_resep"]))
    return hasil[:top_n]


def detail_perhitungan(query, bahan_resep):
    """Bahan antara dan gabungan untuk satu pasangan, dipakai di contoh manual."""
    return {
        "irisan": sorted(query & bahan_resep),
        "gabungan": sorted(query | bahan_resep),
        "n_irisan": len(query & bahan_resep),
        "n_gabungan": len(query | bahan_resep),
        "n_query": len(query),
        "n_resep": len(bahan_resep),
    }
