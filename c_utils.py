
def input_angka(pesan):
    while True:
        try:
            teks = input(pesan)
            teks = teks.replace(".", "").replace(",", "")
            angka = float(teks)

            if angka <= 0:
                print("Angka harus lebih dari 0!")
                continue

            return angka

        except ValueError:
            print("Masukkan angka yang valid!")


def format_rupiah(angka):
    return f"Rp{angka:,.0f}".replace(",", ".")


def garis():
    print("=" * 45)
