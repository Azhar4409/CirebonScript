# CirebonScript

CirebonScript adalah **bahasa pemrograman sederhana berbasis interpreter Python** yang dibuat untuk belajar, eksperimen, dan eksplorasi pembuatan bahasa pemrograman dengan pendekatan lokal.

Project ini dilengkapi dengan **VS Code Extension** agar penulisan kode CirebonScript lebih nyaman.

---

## ✨ Fitur Utama

* Sintaks sederhana dan mudah dibaca
* Interpreter ditulis menggunakan **Python**
* Kata kunci berbasis bahasa lokal
* VS Code extension (syntax highlighting & basic support)
* Cocok untuk pembelajaran dan eksperimen

---

## 📁 Struktur Project

```
cirebonscript/
├─ cirebon/                 # Core bahasa / interpreter (Python)
├─ cirebonscript-vscode/    # VS Code extension
├─ examples/                # Contoh kode CirebonScript
├─ main.py                  # Entry point interpreter
├─ install.sh               # Installer Linux / macOS
├─ install.ps1              # Installer Windows (PowerShell)
└─ README.md
```

---

## 🚀 Instalasi

### Windows (PowerShell)

Jalankan PowerShell **sebagai Administrator**:

```powershell
powershell -ExecutionPolicy Bypass -File install.ps1
```

### Linux / macOS

```bash
chmod +x install.sh
./install.sh
```

Jika instalasi berhasil, CirebonScript dan extension akan siap digunakan.

---

## 🧪 Contoh Kode

```cirebon
sing jeneng = "CirebonScript"

tulis "Halo saka " lan jeneng
```

---

## 📘 Kamus Kata Kunci (Cheatsheet)

| CirebonScript | Python    | Fungsi                               |
| ------------- | --------- | ------------------------------------ |
| `sing`        | variabel  | Membuat variabel                     |
| `tulis`       | `print()` | Menampilkan teks                     |
| `ari`         | `if`      | Kondisi jika                         |
| `beli`        | `else`    | Kondisi selain                       |
| `wis`         | end block | Akhir blok                           |
| `lan`         | `and`     | Operator logika DAN                  |
| `utawa`       | `or`      | Operator logika ATAU                 |
| `dudu`        | `not`     | Operator logika BUKAN                |
| `bener`       | `True`    | Nilai benar                          |
| `salah`       | `False`   | Nilai salah                          |
| `gambar`      | —         | Output visual / aset (eksperimental) |

> Interpreter CirebonScript ditulis menggunakan Python. Kolom Python digunakan sebagai pembanding konsep.

---

## 📦 VS Code Extension

Folder `cirebonscript-vscode` berisi ekstensi VS Code untuk:

* Syntax highlighting
* Basic language support

Extension akan otomatis terpasang melalui script installer.
Jika belum muncul, **restart VS Code**.

---

## 🧠 Tujuan Project

* Media belajar membuat bahasa pemrograman
* Eksperimen interpreter Python
* Pengembangan bahasa scripting personal / lokal

---

## 📄 Lisensi

MIT License

---

## ✍️ Author

Dibuat oleh **Kevan Mohammed Asghar**

---

> Project ini masih tahap awal (experimental). Struktur dan sintaks bisa berubah.
