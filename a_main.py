
from b_finance import (
    load_data,
    tambah_transaksi,
    hitung_saldo,
    tampilkan_riwayat,
    cari_kategori
)

from c_utils import input_angka, format_rupiah, garis


def tampilkan_dashboard(data):
    pemasukan, pengeluaran, saldo = hitung_saldo(data)

    garis()
    print("       PERSONAL FINANCE TRACKER")
    garis()

    print("TOTAL PEMASUKAN  :", format_rupiah(pemasukan))
    print("TOTAL PENGELUARAN:", format_rupiah(pengeluaran))
    print("SALDO SAAT INI   :", format_rupiah(saldo))

    garis()


def main():
    data = load_data()

    while True:
        print("\n===== PERSONAL FINANCE TRACKER =====")
        print("1. Tambah Pemasukan")
        print("2. Tambah Pengeluaran")
        print("3. Lihat Dashboard")
        print("4. Riwayat Transaksi")
        print("5. Cari Berdasarkan Kategori")
        print("6. Keluar")

        pilihan = input("\nPilih menu (1-6): ").strip()

        if pilihan in ("1", "2"):

            jenis = "pemasukan" if pilihan == "1" else "pengeluaran"

            print(f"\nTAMBAH {jenis.upper()}")

            jumlah = input_angka("Jumlah uang: ")

            kategori = input("Kategori: ").strip()

            if not kategori:
                print("Kategori tidak boleh kosong!")
                continue

            keterangan = input("Keterangan: ").strip()

            if not keterangan:
                print("Keterangan tidak boleh kosong!")
                continue

            tambah_transaksi(
                data,
                jenis,
                jumlah,
                kategori,
                keterangan
            )

        elif pilihan == "3":
            tampilkan_dashboard(data)

        elif pilihan == "4":
            tampilkan_riwayat(data)

        elif pilihan == "5":
            kategori = input("Masukkan kategori: ").strip()

            if kategori:
                cari_kategori(data, kategori)
            else:
                print("Kategori tidak boleh kosong!")

        elif pilihan == "6":
            print("\nTerima kasih sudah menggunakan aplikasi!")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()