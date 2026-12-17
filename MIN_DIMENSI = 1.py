MIN_DIMENSI = 1
MAX_DIMENSI = 5
MIN_ELEMEN = -1_000_000_000
MAX_ELEMEN = 1_000_000_000


def analisis_matriks() -> None:
    """Menjalankan proses input matriks 2D, perhitungan statistik, dan tampilkan hasil."""
    print("\n=== APLIKASI ANALISIS NILAI MATRIK / ARRAY (CLI) ===")
    baris = baca_bilangan_bulat(
        f"Masukkan jumlah baris ({MIN_DIMENSI}-{MAX_DIMENSI}): ", MIN_DIMENSI, MAX_DIMENSI
    )
    kolom = baca_bilangan_bulat(
        f"Masukkan jumlah kolom ({MIN_DIMENSI}-{MAX_DIMENSI}): ", MIN_DIMENSI, MAX_DIMENSI
    )

    matriks: list[list[int]] = []
    total = 0
    nilai_maksimum: int | None = None

    for i in range(baris):
        baris_elemen: list[int] = []
        for j in range(kolom):
            elemen = baca_bilangan_bulat(
                f"Input elemen [{i}][{j}]: ", MIN_ELEMEN, MAX_ELEMEN
            )
            baris_elemen.append(elemen)
            total += elemen
            if nilai_maksimum is None or elemen > nilai_maksimum:
                nilai_maksimum = elemen
        matriks.append(baris_elemen)

    jumlah_elemen = baris * kolom
    rata_rata = total / jumlah_elemen

    print("\n--- Ringkasan Matriks ---")
    for i in range(baris):
        baris_str = " | ".join(
            f"elemen [{i}][{j}]: {matriks[i][j]}" for j in range(kolom)
        )
        print(baris_str)

    print(f"\nTotal = {total} | Rata-rata = {rata_rata:.2f} | Nilai Maksimum = {nilai_maksimum}")


def menu_utama() -> None:
    """Menampilkan menu interaktif CLI untuk perhitungan matematis & array."""
    while True:
        print("\n===============================================")
        print("   APLIKASI PERHITUNGAN MATEMATIS & ARRAY CLI")
        print("===============================================")
        print("1. Analisis Nilai Matrik / Array (Total, Rata-rata, Maksimum)")
        print("2. Keluar")

        pilihan = baca_bilangan_bulat("Pilih menu [1-2]: ", 1, 2)

        if pilihan == 1:
            analisis_matriks()
        elif pilihan == 2:
            print("Terima kasih. Program selesai.")
            break


if __name__ == "__main__":
    menu_utama()