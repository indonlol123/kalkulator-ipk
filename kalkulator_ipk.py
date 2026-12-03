#!/usr/bin/env python3
"""Kalkulator IPK — hitung Indeks Prestasi Kumulatif dari daftar mata kuliah.

Cara pakai singkat:
    python kalkulator_ipk.py tambah "Metodologi Penelitian" 3 A
    python kalkulator_ipk.py daftar
    python kalkulator_ipk.py ipk
    python kalkulator_ipk.py prediksi 20 3.50

Data tersimpan di nilai.json di folder yang sama.
Hanya memakai pustaka standar Python (tanpa instalasi tambahan).
"""

import argparse
import json
import os
import sys

FILE_DATA = "nilai.json"

# Bobot nilai huruf (skala umum perguruan tinggi di Indonesia).
BOBOT = {"A": 4.00, "AB": 3.50, "B": 3.00, "BC": 2.50,
         "C": 2.00, "D": 1.00, "E": 0.00}


def angka_ke_huruf(nilai):
    """Ubah nilai angka 0-100 menjadi nilai huruf."""
    if nilai >= 85:
        return "A"
    if nilai >= 80:
        return "AB"
    if nilai >= 75:
        return "B"
    if nilai >= 70:
        return "BC"
    if nilai >= 65:
        return "C"
    if nilai >= 55:
        return "D"
    return "E"


def normalisasi_nilai(teks):
    """Terima nilai huruf (A, AB, B, ...) atau angka 0-100, kembalikan huruf.

    Mengembalikan None kalau input tidak dikenali.
    """
    teks = teks.strip().upper()
    if teks in BOBOT:
        return teks
    try:
        angka = float(teks)
    except ValueError:
        return None
    if 0 <= angka <= 100:
        return angka_ke_huruf(angka)
    return None


def muat_data():
    """Baca nilai.json; kembalikan list kosong kalau belum ada."""
    if not os.path.exists(FILE_DATA):
        return []
    with open(FILE_DATA, "r", encoding="utf-8") as f:
        return json.load(f)


def simpan_data(data):
    with open(FILE_DATA, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def hitung_ipk(data):
    """Kembalikan (total_sks, total_mutu, ipk)."""
    total_sks = sum(item["sks"] for item in data)
    total_mutu = sum(item["sks"] * BOBOT[item["nilai"]] for item in data)
    ipk = total_mutu / total_sks if total_sks else 0.0
    return total_sks, total_mutu, ipk


def predikat(ipk):
    if ipk >= 3.51:
        return "Dengan Pujian (Cumlaude)"
    if ipk >= 3.01:
        return "Sangat Memuaskan"
    if ipk >= 2.76:
        return "Memuaskan"
    if ipk >= 2.00:
        return "Cukup"
    return "Kurang"


def perintah_tambah(args):
    nilai = normalisasi_nilai(args.nilai)
    if nilai is None:
        print(f"Nilai tidak dikenal: {args.nilai!r}. "
              "Pakai huruf A/AB/B/BC/C/D/E atau angka 0-100.")
        return 1
    if args.sks <= 0:
        print("SKS harus lebih dari 0.")
        return 1
    data = muat_data()
    for item in data:
        if item["matkul"].lower() == args.matkul.lower():
            print(f"Mata kuliah {args.matkul!r} sudah ada. "
                  "Hapus dulu kalau mau mengganti nilainya.")
            return 1
    data.append({"matkul": args.matkul, "sks": args.sks, "nilai": nilai})
    simpan_data(data)
    print(f"Ditambahkan: {args.matkul} ({args.sks} SKS, nilai {nilai}, "
          f"bobot {BOBOT[nilai]:.2f}).")
    return 0


def perintah_hapus(args):
    data = muat_data()
    baru = [item for item in data
            if item["matkul"].lower() != args.matkul.lower()]
    if len(baru) == len(data):
        print(f"Tidak ditemukan mata kuliah {args.matkul!r}.")
        return 1
    simpan_data(baru)
    print(f"Dihapus: {args.matkul}.")
    return 0


def perintah_daftar(_args):
    data = muat_data()
    if not data:
        print("Belum ada mata kuliah. Tambah dengan perintah 'tambah', "
              "atau coba 'contoh' untuk data contoh.")
        return 0
    print(f"{'Mata Kuliah':<40} {'SKS':>4} {'Nilai':>6} {'Bobot':>6} "
          f"{'Mutu':>7}")
    print("-" * 67)
    for item in data:
        bobot = BOBOT[item["nilai"]]
        print(f"{item['matkul']:<40} {item['sks']:>4} {item['nilai']:>6} "
              f"{bobot:>6.2f} {item['sks'] * bobot:>7.2f}")
    print("-" * 67)
    total_sks, total_mutu, ipk = hitung_ipk(data)
    print(f"{'TOTAL':<40} {total_sks:>4} {'':>6} {'':>6} {total_mutu:>7.2f}")
    print(f"IPK sementara: {ipk:.2f}")
    return 0


def perintah_ipk(_args):
    data = muat_data()
    if not data:
        print("Belum ada mata kuliah. Tambah dulu dengan perintah 'tambah'.")
        return 1
    total_sks, total_mutu, ipk = hitung_ipk(data)
    print(f"Jumlah mata kuliah : {len(data)}")
    print(f"Total SKS          : {total_sks}")
    print(f"Total mutu         : {total_mutu:.2f}")
    print(f"IPK                : {ipk:.2f}")
    print(f"Predikat           : {predikat(ipk)}")
    return 0


def perintah_prediksi(args):
    """Hitung IPK minimal semester depan agar IPK akhir mencapai target."""
    data = muat_data()
    total_sks, total_mutu, ipk = hitung_ipk(data)
    if total_sks == 0:
        print("Belum ada mata kuliah. Tambah dulu dengan perintah 'tambah'.")
        return 1
    if not 0 < args.target <= 4.00:
        print("Target IPK harus di antara 0 dan 4.00.")
        return 1
    if args.sks <= 0:
        print("SKS semester depan harus lebih dari 0.")
        return 1
    butuh_mutu = args.target * (total_sks + args.sks) - total_mutu
    butuh_ipk = butuh_mutu / args.sks
    print(f"IPK saat ini       : {ipk:.2f} ({total_sks} SKS)")
    print(f"Target IPK         : {args.target:.2f}")
    print(f"SKS semester depan : {args.sks}")
    if butuh_ipk <= 0:
        print("Target sudah tercapai — IPK-mu tidak akan turun di bawah "
              "target walau semester depan nilaimu 0.")
    elif butuh_ipk > 4.00:
        print(f"Target tidak mungkin tercapai: butuh IPK semester depan "
              f"{butuh_ipk:.2f} (maksimal 4.00).")
    else:
        print(f"IPK minimal semester depan: {butuh_ipk:.2f}")
        if butuh_ipk >= 3.51:
            print("Artinya hampir semua mata kuliah harus dapat A.")
        elif butuh_ipk >= 3.01:
            print("Artinya rata-rata nilaimu harus B ke atas.")
        elif butuh_ipk >= 2.00:
            print("Artinya rata-rata nilaimu cukup C ke atas.")
    return 0


CONTOH = [
    ("Metodologi Penelitian", 3, "A"),
    ("Pemrograman Web", 3, "B"),
    ("Basis Data", 3, "AB"),
    ("Kecerdasan Buatan", 3, "B"),
    ("Statistika", 2, "A"),
]


def perintah_contoh(_args):
    if os.path.exists(FILE_DATA) and muat_data():
        print("nilai.json sudah berisi data. Hapus dulu kalau mau "
              "memakai data contoh.")
        return 1
    simpan_data([{"matkul": m, "sks": s, "nilai": n} for m, s, n in CONTOH])
    print(f"Data contoh ({len(CONTOH)} mata kuliah) disimpan ke nilai.json.")
    print("Jalankan 'daftar' atau 'ipk' untuk melihat hasilnya.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="kalkulator_ipk.py",
        description="Hitung IPK dari daftar mata kuliah.")
    sub = parser.add_subparsers(dest="perintah", required=True)

    p = sub.add_parser("tambah", help="Tambah satu mata kuliah")
    p.add_argument("matkul", help="Nama mata kuliah")
    p.add_argument("sks", type=int, help="Jumlah SKS")
    p.add_argument("nilai", help="Nilai huruf (A/AB/B/BC/C/D/E) atau angka 0-100")
    p.set_defaults(fungsi=perintah_tambah)

    p = sub.add_parser("hapus", help="Hapus satu mata kuliah")
    p.add_argument("matkul", help="Nama mata kuliah")
    p.set_defaults(fungsi=perintah_hapus)

    p = sub.add_parser("daftar", help="Tampilkan semua mata kuliah + IPK sementara")
    p.set_defaults(fungsi=perintah_daftar)

    p = sub.add_parser("ipk", help="Hitung IPK dan predikat")
    p.set_defaults(fungsi=perintah_ipk)

    p = sub.add_parser("prediksi",
                       help="IPK minimal semester depan untuk mencapai target")
    p.add_argument("sks", type=int, help="SKS yang diambil semester depan")
    p.add_argument("target", type=float, help="Target IPK akhir (mis. 3.50)")
    p.set_defaults(fungsi=perintah_prediksi)

    p = sub.add_parser("contoh", help="Isi data contoh supaya bisa langsung dicoba")
    p.set_defaults(fungsi=perintah_contoh)

    args = parser.parse_args(argv)
    return args.fungsi(args)


if __name__ == "__main__":
    sys.exit(main())
