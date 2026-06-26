import sys
import time

def mengetik(text, speed=0.01):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()
def waktuJalan(jarakKm):
    waktuperKm = 13
    totalWaktu = jarakKm * waktuperKm
    return totalWaktu
def formatWaktu(totalMenit):
    jam = totalMenit // 60
    menit = totalMenit % 60
    if jam > 0:
        return f"{jam} jam dan {menit} menit"
    else:
        return f"{menit} menit"
def main():
    try:
        jarak_km = float(input("Masukkan Jarak dalam KM: "))
        total_waktu = waktuJalan(jarak_km)
        waktu = formatWaktu(total_waktu)
        mengetik(f"Perjalanan anda {jarak_km} km membutuhkan waktu {waktu}.")
    except ValueError:
        mengetik("Input tidak Valid.")
if __name__ == "__main__":
    main() 