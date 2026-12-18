
import json
from pathlib import Path
from datetime import datetime

FILE_DATA = Path(__file__).with_name("transactions.json")


def load_data():
    if not FILE_DATA.exists():
        return []

    try:
        with open(FILE_DATA, "r", encoding="utf-8") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Peringatan: Data tidak dapat dibaca.")
        return []


def save_data(data):
    with open(FILE_DATA, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def tambah_transaksi(data, jenis, jumlah, kategori, keterangan):
    transaksi = {
        "jenis": jenis,
        "jumlah": jumlah,
        "kategori": kategori,
        "keterangan": keterangan,
        "tanggal": datetime.now().strftime("%d-%m-%Y %H:%M")
    }

    data.append(transaksi)
    save_data(data)
    print("\nTransaksi berhasil disimpan!")


def hitung_saldo(data):
    pemasukan = sum(
        t["jumlah"] for t in data
        if t["jenis"] == "pemasukan"
    )

    pengeluaran = sum(
        t["jumlah"] for t in data
        if t["jenis"] == "pengeluaran"
    )

    return pemasukan, pengeluaran, pemasukan - pengeluaran


def tampilkan_riwayat(data):
    if not data:
        print("\nBelum ada transaksi.")
        return

    print("\n========== RIWAYAT TRANSAKSI ==========")

    for i, t in enumerate(data, start=1):
        print(f"\n{i}. {t['jenis'].upper()}")
        print(f"   Jumlah: Rp{t['jumlah']:,.0f}")
        print(f"   Kategori: {t['kategori']}")
        print(f"   Keterangan: {t['keterangan']}")
        print(f"   Tanggal: {t['tanggal']}")


def cari_kategori(data, kategori):
    hasil = [
        t for t in data
        if t["kategori"].casefold() == kategori.casefold()
    ]

    if not hasil:
        print("\nTransaksi tidak ditemukan.")
        return

    for t in hasil:
        print(
            f"{t['tanggal']} | {t['jenis']} | "
            f"Rp{t['jumlah']:,.0f} | {t['keterangan']}"
        )