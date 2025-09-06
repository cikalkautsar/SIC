def konversi_suhu(angka, asal, tujuan):
    asal = asal.lower()
    tujuan = tujuan.lower()

    # Konversi dari Celsius
    if asal == "c" and tujuan == "f":
        return (angka * 9/5) + 32
    elif asal == "c" and tujuan == "k":
        return angka + 273.15

    # Konversi dari Fahrenheit
    elif asal == "f" and tujuan == "c":
        return (angka - 32) * 5/9
    elif asal == "f" and tujuan == "k":
        return (angka - 32) * 5/9 + 273.15

    # Konversi dari Kelvin
    elif asal == "k" and tujuan == "c":
        return angka - 273.15
    elif asal == "k" and tujuan == "f":
        return (angka - 273.15) * 9/5 + 32

    # Jika input satuan tidak valid
    else:
        return "Kesalahan: satuan suhu tidak valid!"
