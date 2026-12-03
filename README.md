# Simulasi Pertumbuhan Penduduk Malaysia (1970–2024)
Model Logistik `dP/dt = rP(1 − P/K)` diselesaikan dengan **Metode Euler** (implementasi manual, tanpa solver ODE), dibandingkan dengan data DOSM Malaysia.

TA-09 Praktikum Pemodelan dan Simulasi · Rizki Hasan Fauzi (301240071) · 5B Teknik Informatika, UNIBBA

## Isi repositori
| File / folder | Fungsi |
|---|---|
| `.streamlit/config.toml` | Konfigurasi tema dan tampilan aplikasi Streamlit |
| `hasil/` | Output grafik dan tabel analisis (`01_data_asli.png`, `02_simulasi_euler_vs_data.png`, `03_error_per_tahun.png`, `04_tabel_step_size.csv`, `05_proyeksi_2050.png`) |
| `templates/index.html` | Templat halaman HTML untuk antarmuka web |
| `.gitignore` | Daftar file dan folder yang diabaikan Git |
| `app.py` | Aplikasi Streamlit (slider r, K, h, grafik data vs Euler, MSE real-time) |
| `dataset.csv` | Data olahan: `year`, `population` (ribu jiwa), total Malaysia 1970–2024 |
| `README.md` | Dokumentasi dan panduan penggunaan repositori |
| `requirements.txt` | Dependensi Python/Streamlit |
| `TA09_ModSim_301240071_RizkiHasanFauzi.ipynb` | Notebook Colab (load data → Euler → analisis error) |

## Menjalankan Streamlit (lokal)
```bash
pip install -r requirements.txt
streamlit run app.py

## Sumber data
DOSM Malaysia – Population Table: State (https://open.dosm.gov.my/data-catalogue/population_state), via Kaggle *Malaysia Population State*. Data dijumlahkan seluruh negara bagian dengan filter `sex=both`, `age=overall`, `ethnicity=overall`.
