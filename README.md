# Kalkulator IPK

Aplikasi baris perintah (CLI) sederhana untuk menghitung Indeks Prestasi
Kumulatif (IPK) dari daftar mata kuliah, berbahasa Indonesia. Dibuat dengan
Python, hanya memakai pustaka standar (tidak butuh instalasi tambahan).

## Cara memakai

```bash
# Tambah mata kuliah (nilai bisa huruf A/AB/B/BC/C/D/E atau angka 0-100)
python kalkulator_ipk.py tambah "Metodologi Penelitian" 3 A
python kalkulator_ipk.py tambah "Pemrograman Web" 3 82
python kalkulator_ipk.py tambah "Basis Data" 3 B

# Lihat semua mata kuliah + IPK sementara
python kalkulator_ipk.py daftar

# Hitung IPK dan predikat kelulusan
python kalkulator_ipk.py ipk

# Prediksi: IPK minimal semester depan (20 SKS) supaya IPK akhir 3.50
python kalkulator_ipk.py prediksi 20 3.50

# Hapus satu mata kuliah
python kalkulator_ipk.py hapus "Basis Data"

# Isi data contoh supaya langsung bisa dicoba
python kalkulator_ipk.py contoh
```

Data tersimpan di `nilai.json` di folder yang sama.

## Perintah

| Perintah | Fungsi |
|----------|--------|
| `tambah <matkul> <sks> <nilai>` | Tambah satu mata kuliah |
| `hapus <matkul>` | Hapus satu mata kuliah |
| `daftar` | Tampilkan semua mata kuliah dan IPK sementara |
| `ipk` | Hitung IPK, total SKS, dan predikat |
| `prediksi <sks> <target>` | IPK minimal semester depan untuk mencapai target IPK |
| `contoh` | Isi data contoh (5 mata kuliah) |

## Skala nilai

| Nilai huruf | Bobot | Nilai angka |
|-------------|-------|-------------|
| A | 4.00 | 85–100 |
| AB | 3.50 | 80–84 |
| B | 3.00 | 75–79 |
| BC | 2.50 | 70–74 |
| C | 2.00 | 65–69 |
| D | 1.00 | 55–64 |
| E | 0.00 | di bawah 55 |

IPK dihitung sebagai total mutu (SKS × bobot) dibagi total SKS.

Predikat kelulusan (umum): ≥ 3.51 Dengan Pujian (Cumlaude),
3.01–3.50 Sangat Memuaskan, 2.76–3.00 Memuaskan, 2.00–2.75 Cukup.

## Contoh keluaran

```text
$ python kalkulator_ipk.py contoh
Data contoh (5 mata kuliah) disimpan ke nilai.json.
Jalankan 'daftar' atau 'ipk' untuk melihat hasilnya.

$ python kalkulator_ipk.py ipk
Jumlah mata kuliah : 5
Total SKS          : 14
Total mutu         : 48.50
IPK                : 3.46
Predikat           : Sangat Memuaskan

$ python kalkulator_ipk.py prediksi 20 3.50
IPK saat ini       : 3.46 (14 SKS)
Target IPK         : 3.50
SKS semester depan : 20
IPK minimal semester depan: 3.52
Artinya hampir semua mata kuliah harus dapat A.
```

## Lisensi

MIT — lihat `LICENSE`.

## Versi Android

Kalkulator IPK juga tersedia sebagai aplikasi Android. Unduh APK dari [GitHub Releases](https://github.com/indonlol123/kalkulator-ipk/releases/latest), lalu pasang berkas `kalkulator-ipk-v1.0.0.apk`. Kode sumber Android dan cara build ulang ada di folder [`android/`](android/).
