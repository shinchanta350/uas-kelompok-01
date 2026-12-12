"""Tahap preprocessing: pembersihan dan normalisasi daftar bahan resep."""

import csv

# Kamus sinonim: bentuk yang sering ditulis berbeda -> bentuk baku
SINONIM = {
    "cabe": "cabai",
    "cabe merah": "cabai",
    "cabai merah": "cabai",
    "cabai rawit": "cabai",
    "gula pasir": "gula",
    "gula jawa": "gula aren",
    "gula merah": "gula aren",
    "garam halus": "garam",
    "minyak goreng": "minyak",
    "kecap manis": "kecap",
    "telor": "telur",
    "tempe kedelai": "tempe",
    "daging": "daging sapi",
    "santan kelapa": "santan",
}


def bersihkan_bahan(teks):
    """Ubah string 'ayam;bawang putih;garam' menjadi himpunan bahan baku."""
    hasil = set()
    for bagian in str(teks).split(";"):
        bahan = " ".join(bagian.strip().lower().split())
        if not bahan:
            continue
        hasil.add(SINONIM.get(bahan, bahan))
    return hasil


def muat_data(path):
    """Baca dataset resep dan tambahkan kolom himpunan bahan."""
    data = []
    with open(path, newline="", encoding="utf-8") as berkas:
        for baris in csv.DictReader(berkas):
            baris["nama_resep"] = baris["nama_resep"].strip()
            baris["kategori"] = baris["kategori"].strip()
            baris["bahan_set"] = bersihkan_bahan(baris["bahan"])
            data.append(baris)
    return data


def muat_query(teks):
    """Query pengguna memakai pemisah koma, lalu dibersihkan seperti dokumen."""
    return bersihkan_bahan(teks.replace(",", ";"))
