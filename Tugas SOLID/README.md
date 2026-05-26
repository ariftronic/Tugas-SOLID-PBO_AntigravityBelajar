# Latihan Analisis Prinsip SOLID

## Kelompok
| No | Nama | NIM | Tugas |
|----|------|-----|-------|
| 1 | Anggota 1 | NIM_1 | Analisis SRP & Perbaikan class Hewan |
| 2 | Anggota 2 | NIM_2 | Analisis OCP & Perbaikan subclass hewan |
| 3 | Anggota 3 | NIM_3 | Analisis LSP & ISP + Interface kemampuan |
| 4 | Anggota 4 | NIM_4 | Analisis DIP & Perbaikan Kandang + KebunBinatang |
| 5 | Anggota 5 | NIM_5 | Integrasi, main.py & dokumentasi README |

## Link GitHub
```
https://github.com/username/repository-name
```

---

## 1. Apakah Kode Asli Sudah Memenuhi Semua Prinsip SOLID?

**TIDAK.** Kode program asli melanggar **4 dari 5** prinsip SOLID (OCP, LSP, ISP, DIP). Hanya prinsip SRP yang sebagian terpenuhi.

---

## 2. Analisis Prinsip SOLID pada Kode Asli

### ✅ S - Single Responsibility Principle (SEBAGIAN TERPENUHI)

| Class | Status | Penjelasan |
|-------|--------|------------|
| `Hewan` | ⚠️ Sebagian | Memiliki tanggung jawab terlalu banyak: menyimpan data, makan, dan terbang. Method `terbang()` seharusnya bukan tanggung jawab semua hewan. |
| `Kandang` | ✅ Terpenuhi | Hanya mengelola daftar hewan dan kebersihan kandang. |
| `KebunBinatang` | ✅ Terpenuhi | Hanya mengelola operasi kebun binatang. |

**Pelanggaran:** Class `Hewan` memiliki method `terbang()` yang bukan merupakan kemampuan semua hewan.

---

### ❌ O - Open/Closed Principle (DILANGGAR)

> *"Software entities should be open for extension, but closed for modification."*

**Pelanggaran:**
- Class `Hewan` bersifat **konkret** (bukan abstract), sehingga untuk menambah jenis hewan baru dengan perilaku berbeda, kita harus **memodifikasi** class yang ada.
- Tidak ada mekanisme polymorphism. Semua hewan memiliki behaviour yang sama (`makan` dan `terbang`).
- Jika ingin menambah hewan yang tidak bisa terbang (misalnya Ikan), kita harus **mengubah** class `Hewan` atau method `rawat_semua_hewan`.

```python
# MASALAH: Tidak bisa extend tanpa modify
class Hewan:
    def terbang(self):  # Semua hewan dipaksa bisa terbang
        print(f"{self.nama} sedang terbang.")
```

---

### ❌ L - Liskov Substitution Principle (DILANGGAR)

> *"Subtypes must be substitutable for their base types."*

**Pelanggaran:**
- Jika kita membuat subclass `Ikan(Hewan)`, maka `Ikan` akan mewarisi method `terbang()`.
- Ikan yang "terbang" jelas **tidak logis** dan merusak perilaku program.
- Subclass tidak bisa menggantikan parent class tanpa menimbulkan masalah.

```python
# MASALAH: Ikan mewarisi terbang()
ikan = Hewan("Nemo", "Ikan")
ikan.terbang()  # Output: "Nemo sedang terbang." -> TIDAK MASUK AKAL!
```

---

### ❌ I - Interface Segregation Principle (DILANGGAR)

> *"Clients should not be forced to depend on interfaces they do not use."*

**Pelanggaran:**
- Semua hewan **dipaksa** memiliki method `terbang()`, padahal tidak semua hewan bisa terbang.
- Ikan, Kucing, Gajah, dll. tidak membutuhkan method `terbang()`, tapi tetap memilikinya.
- Seharusnya interface dipisah: yang bisa terbang punya interface sendiri.

```python
# MASALAH: Semua hewan punya terbang() - tidak sesuai ISP
class Hewan:
    def makan(self):    # ✅ Semua hewan makan
        ...
    def terbang(self):  # ❌ TIDAK semua hewan terbang!
        ...
```

---

### ❌ D - Dependency Inversion Principle (DILANGGAR)

> *"High-level modules should not depend on low-level modules. Both should depend on abstractions."*

**Pelanggaran:**
- `KebunBinatang` langsung membuat instance `Kandang()` di dalam `__init__`.
- Ini berarti `KebunBinatang` (high-level) bergantung langsung pada `Kandang` (low-level/concrete).
- Jika kita ingin mengganti jenis kandang (misal `KandangAquarium`), kita harus **mengubah** class `KebunBinatang`.

```python
# MASALAH: Dependensi langsung ke class konkret
class KebunBinatang:
    def __init__(self):
        self.kandang = Kandang()  # ❌ Tightly coupled!
```

---

## 3. Solusi Perbaikan

### Perbaikan SRP - Pisahkan Tanggung Jawab
- Buat class `Hewan` sebagai **abstract class** yang hanya menyimpan data dasar
- Pisahkan tugas kebersihan ke class `PetugasKebersihan`

### Perbaikan OCP - Gunakan Abstract Class & Polymorphism
- Jadikan `Hewan` sebagai **ABC (Abstract Base Class)**
- Buat subclass konkret: `Burung`, `Ikan`, `Kucing`, `Penguin`
- Hewan baru bisa ditambah **tanpa mengubah kode yang ada**

### Perbaikan LSP - Subclass Sesuai Kemampuan
- `Burung` mengimplementasikan `BisaTerbang` -> bisa terbang ✅
- `Ikan` mengimplementasikan `BisaBerenang` -> tidak dipaksa terbang ✅
- `Kucing` mengimplementasikan `BisaBerlari` -> tidak dipaksa terbang ✅
- `Penguin` mengimplementasikan `BisaBerenang` -> burung tapi tidak terbang ✅

### Perbaikan ISP - Pisahkan Interface
- `BisaTerbang` -> hanya untuk hewan yang bisa terbang
- `BisaBerenang` -> hanya untuk hewan yang bisa berenang
- `BisaBerlari` -> hanya untuk hewan yang bisa berlari
- Hewan hanya mengimplementasikan interface yang relevan

### Perbaikan DIP - Gunakan Abstraksi
- Buat `KandangBase` sebagai abstract class
- `KebunBinatang` bergantung pada `KandangBase` (abstraksi), bukan `Kandang` (konkret)
- Kandang di-inject melalui method, bukan dibuat langsung di constructor

---

## 4. Struktur File

```
Tugas SOLID/
├── README.md              # Dokumentasi analisis (file ini)
├── kode_asli.py           # Kode asli yang bermasalah
├── kode_perbaikan.py      # Kode yang sudah diperbaiki (SOLID)
└── main.py                # Demo menjalankan kode perbaikan
```

## Cara Menjalankan

```bash
cd "Tugas SOLID"
python main.py
```

---

## Diagram Class (Setelah Perbaikan)

```
                    ┌──────────────┐
                    │  Hewan (ABC) │
                    │──────────────│
                    │ + nama       │
                    │ + jenis      │
                    │──────────────│
                    │ + makan()*   │
                    │ + bersuara()*│
                    └──────┬───────┘
           ┌───────────┬───┴────┬───────────┐
           ▼           ▼        ▼           ▼
     ┌──────────┐ ┌────────┐ ┌───────┐ ┌─────────┐
     │  Burung  │ │  Ikan  │ │Kucing │ │ Penguin │
     │+BisaTer- │ │+BisaBe-│ │+Bisa- │ │+BisaBe- │
     │ bang     │ │ renang │ │Berlari│ │ renang  │
     └──────────┘ └────────┘ └───────┘ └─────────┘

  ┌─────────────────┐      ┌────────────────────┐
  │ KandangBase(ABC)│◄─────│   KebunBinatang    │
  │─────────────────│ DIP  │────────────────────│
  │+ tambah_hewan() │      │+ tambah_kandang()  │
  │+ get_hewan_list()│     │+ rawat_semua_hewan()│
  │+ bersihkan()    │      └────────────────────┘
  └────────┬────────┘
           ▼
     ┌──────────┐
     │ Kandang  │
     │(Concrete)│
     └──────────┘

  Interfaces (ABC):
  ┌────────────┐  ┌──────────────┐  ┌────────────┐
  │BisaTerbang │  │ BisaBerenang │  │ BisaBerlari│
  │+ terbang() │  │+ berenang()  │  │+ berlari() │
  └────────────┘  └──────────────┘  └────────────┘
```

---

## Pembagian Tugas Kelompok

| Anggota | File yang Dikerjakan | Detail Tugas |
|---------|---------------------|--------------|
| Anggota 1 | `kode_perbaikan.py` | Membuat abstract class `Hewan` + method `makan()` & `bersuara()` |
| Anggota 2 | `kode_perbaikan.py` | Membuat subclass `Burung`, `Ikan`, `Kucing`, `Penguin` |
| Anggota 3 | `kode_perbaikan.py` | Membuat interface `BisaTerbang`, `BisaBerenang`, `BisaBerlari` |
| Anggota 4 | `kode_perbaikan.py` | Membuat `KandangBase`, `Kandang`, `KebunBinatang`, `PetugasKebersihan` |
| Anggota 5 | `main.py`, `README.md` | Integrasi, demo, dan dokumentasi |
