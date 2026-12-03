# Simulasi Pertumbuhan Penduduk Malaysia (1970–2024)
Model Logistik `dP/dt = rP(1 − P/K)` diselesaikan dengan **Metode Euler** (implementasi manual, tanpa solver ODE), dibandingkan dengan data DOSM Malaysia.

TA-09 Praktikum Pemodelan dan Simulasi · Rizki Hasan Fauzi (301240071) · 5B Teknik Informatika, UNIBBA

## Isi repositori
| File / folder | Fungsi |
|---|---|
| `app.py` | Aplikasi Streamlit (slider r, K, h, grafik data vs Euler, MSE real-time) |
| `dataset.csv` | Data olahan: `year`, `population` (ribu jiwa), total Malaysia 1970–2024 |
| `requirements.txt` | Dependensi Streamlit |
| `TA09_ModSim_301240071_RizkiHasanFauzi.ipynb` | Notebook Colab (load data → Euler → analisis error) |
| `vercel-web/` | Web scroll-parallax untuk Vercel (Euler dalam JavaScript) |

## Menjalankan Streamlit (lokal)
```bash
pip install -r requirements.txt
streamlit run app.py
```
Deploy gratis: [share.streamlit.io](https://share.streamlit.io) → pilih repo ini → file utama `app.py`.

## Menjalankan di Google Colab
Buka file `.ipynb` di Colab, jalankan sel dari atas. Saat diminta, upload `dataset.csv`.

## Deploy ke Vercel
Vercel tidak bisa menjalankan server Streamlit, jadi folder `vercel-web/` berisi versi web statis dengan simulator yang sama.
1. Push seluruh folder ini ke GitHub.
2. Di vercel.com → **Add New Project** → import repo.
3. Atur **Root Directory** = `vercel-web`, **Framework Preset** = `Other` (build command dan output directory dikosongkan).
4. Deploy. Hasilnya berupa tautan `*.vercel.app`.

Atau lewat CLI: `cd vercel-web && npx vercel --prod`.

## Sumber data
DOSM Malaysia – Population Table: State (https://open.dosm.gov.my/data-catalogue/population_state), via Kaggle *Malaysia Population State*. Data dijumlahkan seluruh negara bagian dengan filter `sex=both`, `age=overall`, `ethnicity=overall`.
