# My Python Project

Proyek Python sederhana yang siap dikembangkan lebih lanjut.

## Struktur Folder

```
my_python_project/
├── src/
│   └── main.py        # Kode utama
├── tests/
│   └── test_main.py   # Unit tests
├── requirements.txt   # Dependencies
├── .gitignore         # File yang diabaikan Git
└── README.md          # Dokumentasi ini
```

## Cara Menjalankan

### 1. Clone repository
```bash
git clone https://github.com/username/my_python_project.git
cd my_python_project
```

### 2. Buat virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Jalankan program
```bash
python src/main.py
```

### 5. Jalankan tests
```bash
python -m unittest discover tests
```

## Fitur

- `greet(name)` — Menyapa pengguna
- `add(a, b)` — Menjumlahkan dua angka
- `fibonacci(n)` — Menghasilkan deret Fibonacci

## Lisensi

MIT License
