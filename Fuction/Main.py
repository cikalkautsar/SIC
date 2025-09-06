from utils import konversi_suhu

print("=== PROGRAM KONVERSI SUHU ===")

try:
    angka = float(input("Input nilai suhu: "))
    asal = input("Masukkan satuan asal (C/F/K): ").strip()
    tujuan = input("Masukkan satuan tujuan (C/F/K): ").strip()

    konversi = konversi_suhu(angka, asal, tujuan)

    if isinstance(konversi, str):
        print(konversi)
    else:
        print(f"Hasil konversi: {angka}\u00B0{asal} -> {konversi:.1f}\u00B0{tujuan}")

except ValueError:
    print("Input salah: suhu harus berupa angka.")
