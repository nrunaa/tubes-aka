# Binary Search Iteratif vs Rekursif pada Amazon Delivery Dataset

Aplikasi Streamlit untuk membandingkan waktu eksekusi Binary Search versi iteratif dan rekursif. Studi kasusnya adalah mencari data pengiriman paket berdasarkan `Order_ID` pada Amazon Delivery Dataset (43.739 baris, 16 kolom). Proyek ini dibuat untuk Tugas Besar Analisis Kompleksitas Algoritma (CAK2BAB2), S1 Informatika, Universitas Telkom.

Demo: https://logistic-search.streamlit.app/

## Fitur

- Pencarian pesanan berdasarkan `Order_ID`. Tombol Acak mengambil Order_ID dari n data pertama, dan tombol Terburuk mengisi Order_ID dengan elemen terakhir dari n data pertama (kasus terburuk).
- Ukuran data (n) diisi bebas, dari 1 sampai 43.739 (seluruh data).
- Jumlah pengulangan pencarian dapat diatur (100 sampai 10.000, bawaan 1.000).
- Detail pesanan yang ditemukan, ditampilkan sebagai tabel.
- Tabel langkah pencarian (`low`, `mid`, `high`, `arr[mid]`) untuk kedua algoritma.
- Waktu total untuk semua pengulangan, jumlah langkah, dan kesimpulan metode yang lebih cepat.
- Tabel kasus terbaik (elemen tengah, 1 langkah) dan kasus terburuk (elemen terakhir) untuk n yang dipilih, lengkap dengan jumlah langkah, waktu kedua algoritma, dan batas langkah menurut teori (⌊log₂ n⌋ + 1).
- Grafik dan tabel waktu terhadap ukuran data pada n = 1.000, 5.000, 10.000, 20.000, 43.739, ditambah n yang Anda isi. Target yang dicari adalah elemen terakhir pada tiap ukuran (kasus terburuk).

## Cara kerja algoritma

Data diurutkan menaik berdasarkan `Order_ID` lebih dulu. Setelah itu kedua algoritma membagi dua ruang pencarian pada setiap langkah.

**Iteratif.** Satu perulangan `while low <= high` menghitung `mid = (low + high) // 2`. Jika `arr[mid]` sama dengan target, indeks dikembalikan. Jika `arr[mid]` lebih kecil, `low` dipindah ke `mid + 1`. Jika lebih besar, `high` dipindah ke `mid - 1`. Variabel yang dipakai hanya `low`, `high`, dan `mid`.

**Rekursif.** Fungsi menghitung `mid` dengan cara yang sama, lalu memanggil dirinya sendiri pada setengah kanan (`mid + 1` sampai `high`) atau setengah kiri (`low` sampai `mid - 1`). Rekursi berhenti ketika data ditemukan atau `low > high`. Setiap panggilan menambah satu stack frame.

Kedua algoritma menjalankan jumlah langkah yang sama. Selisih waktu berasal dari cara keduanya dijalankan, bukan dari logika pencariannya.

## Kompleksitas

| Aspek | Iteratif | Rekursif |
|---|---|---|
| Waktu, kasus terbaik | O(1) | O(1) |
| Waktu, kasus rata-rata | O(log n) | O(log n) |
| Waktu, kasus terburuk | O(log n) | O(log n) |
| Memori | O(1) | O(log n) |

Biaya pengurutan awal adalah O(n log n) dan terpisah dari biaya pencarian.

## Struktur file

```
.
├── app.py                        # aplikasi Streamlit dan kedua algoritma
├── amazon_delivery.csv           # dataset mentah dari Kaggle
├── amazon_delivery_cleaned.csv   # dataset hasil pembersihan (43.739 baris, 16 kolom)
├── amazon_delivery_data_cleaning.ipynb  # notebook pembersihan data
├── grafik_waktu.py               # skrip matplotlib untuk grafik di laporan
├── requirements.txt              # dependensi
└── README.md
```

## Pembersihan data

Notebook `amazon_delivery_data_cleaning.ipynb` membaca `amazon_delivery.csv` dan menyimpan hasilnya sebagai `amazon_delivery_cleaned.csv`, yang dipakai aplikasi.

- Spasi di awal dan akhir teks dihapus. Nilai teks `NaN` (91 nilai pada `Order_Time` dan `Traffic`) dijadikan nilai kosong.
- Format tanggal diseragamkan menjadi `YYYY-MM-DD`, dan format waktu menjadi `HH:MM:SS`.
- Nilai tidak valid dikosongkan, bukan diisi: 38 nilai `Agent_Age` di bawah 18 tahun, 53 nilai `Agent_Rating` di luar 1 sampai 5, dan koordinat di luar rentang India (3.693 baris `Store_Latitude`, 3.532 `Store_Longitude`, 3.505 `Drop_Latitude` dan `Drop_Longitude`).
- Batas usia 18 sampai 60 tahun dan rentang koordinat (latitude 6 sampai 38, longitude 68 sampai 98) adalah asumsi aturan pembersihan.
- Tidak ada baris yang dihapus, dan `Order_ID` tidak diubah (tidak ada yang kosong atau duplikat).

Menjalankan notebook pada `amazon_delivery.csv` menghasilkan file yang identik dengan `amazon_delivery_cleaned.csv` di repo ini.

## Cara menjalankan

```bash
pip install streamlit pandas
streamlit run app.py
```

Jalankan perintah dari folder yang berisi `app.py` dan `amazon_delivery_cleaned.csv`, karena aplikasi membaca CSV lewat path relatif. Dependensi juga dapat dipasang dengan `pip install -r requirements.txt`.

## Sumber dataset

Amazon Delivery Dataset, Kaggle: https://www.kaggle.com/datasets/sujalsuthar/amazon-delivery-dataset

## Anggota tim

| Nama | NIM |
|---|---|
| Muhammad Zehan Royyan Wahyudi | 103012500281 |
| Muhammad Gathan Alghifari | 103012530014 |
| Nahdah Runa Musyaffa | 103012530054 |

S1 Informatika, Universitas Telkom, Bandung.
