"""Simulasi Pertumbuhan Penduduk Malaysia (1970-2024) - Model Logistik + Metode Euler.
TA-09 Praktikum Pemodelan dan Simulasi | Rizki Hasan Fauzi - 301240071"""
import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Simulasi Populasi Malaysia", page_icon="📈", layout="wide")
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;500;600&display=swap');
html,body,[class*="css"]{font-family:'Inter',sans-serif}
.stApp{background:linear-gradient(#0d0a2b,#1a1040 60%,#2a1650)}
.hero{position:relative;overflow:hidden;text-align:center;padding:3.2rem 1rem 2.6rem;border-radius:16px;margin-bottom:1.2rem;
background:linear-gradient(#4a3a8f,#c8607a 65%,#ffb066);color:#fff}
.hero h1{font-family:'Anton',sans-serif;font-weight:400;letter-spacing:.5em;padding-left:.5em;font-size:3rem;margin:0;color:#fff;animation:rise .9s ease both}
.hero p{letter-spacing:.45em;opacity:.85;margin:.6rem 0 0;font-size:.85rem;animation:rise 1.2s ease both}
.hero::after{content:"";position:absolute;left:calc(50% - 45px);bottom:0;width:90px;height:46%;
background:repeating-linear-gradient(180deg,transparent 0 12px,rgba(240,246,255,.65) 12px 17px,transparent 17px 46px);
-webkit-mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);animation:flow 1s linear infinite}
@keyframes flow{to{background-position-y:46px}}@keyframes rise{from{opacity:0;transform:translateY(24px)}}
[data-testid="stMetric"]{background:rgba(20,12,60,.6);border:1px solid rgba(255,255,255,.12);border-left:3px solid #ff8a3d;border-radius:10px;padding:.8rem 1rem}
[data-testid="stSidebar"]{background:#120d38}
</style>""", unsafe_allow_html=True)


# ---------- Model & Metode Euler (murni, tanpa solver ODE) ----------
def model_logistik(t, P, r, K):
    """dP/dt = r * P * (1 - P/K)"""
    return r * P * (1 - P / K)


def euler_method(func, t0, y0, h, durasi, params):
    """Input: t0, y0, step size h, durasi, parameter. Output: array waktu & hasil."""
    n = int(round(durasi / h))
    t, y = np.zeros(n + 1), np.zeros(n + 1)
    t[0], y[0] = t0, y0
    for i in range(n):
        y[i + 1] = y[i] + h * func(t[i], y[i], *params)  # y_{n+1} = y_n + h f(t_n, y_n)
        t[i + 1] = t[i] + h
    return t, y


def eksak(t, t0, P0, r, K):
    return K / (1 + ((K - P0) / P0) * np.exp(-r * (t - t0)))


def hitung_mse(df, t, y):
    pred = np.interp(df["year"], t, y)
    return float(np.mean((pred - df["juta"]) ** 2))


def fit_grid(df, h):
    """Cari (r, K) dengan MSE terkecil memakai Euler (grid search, divektorkan)."""
    yrs, obs = df["year"].values, df["juta"].values
    t0, P0 = yrs[0], obs[0]
    n = int(round((yrs[-1] - t0) / h))
    R, KK = np.meshgrid(np.arange(0.010, 0.0801, 0.001), np.arange(34, 90.1, 0.5), indexing="ij")
    P = np.full(R.shape, P0)
    traj = [P]
    for _ in range(n):
        P = P + h * R * P * (1 - P / KK)
        traj.append(P)
    traj = np.array(traj)
    pos = (yrs - t0) / h
    lo = np.clip(np.floor(pos).astype(int), 0, n - 1)
    w = (pos - lo)[:, None, None]
    pred = traj[lo] * (1 - w) + traj[lo + 1] * w
    mse = ((pred - obs[:, None, None]) ** 2).mean(axis=0)
    i, j = np.unravel_index(mse.argmin(), mse.shape)
    return round(float(R[i, j]), 3), round(float(KK[i, j]), 1)


@st.cache_data
def load_data():
    df = pd.read_csv("dataset.csv")
    df["juta"] = df["population"] / 1000  # ribu jiwa -> juta jiwa
    return df


df = load_data()
T0, P0, TL = int(df["year"].iloc[0]), float(df["juta"].iloc[0]), int(df["year"].iloc[-1])

DEFAULT = {"r": 0.037, "K": 52.8, "h": 1.0, "akhir": 2050}
for k, v in DEFAULT.items():
    st.session_state.setdefault(k, v)


def aksi_fit():
    st.session_state.r, st.session_state.K = fit_grid(df, st.session_state.h)


def aksi_reset():
    for k, v in DEFAULT.items():
        st.session_state[k] = v


# ---------- Sidebar ----------
with st.sidebar:
    st.header("⚙️ Parameter")
    st.slider("Laju pertumbuhan (r) per tahun", 0.005, 0.080, step=0.001, format="%.3f", key="r")
    st.slider("Kapasitas / daya dukung (K), juta jiwa", 34.0, 90.0, step=0.5, key="K")
    st.slider("Step size (h), tahun", 0.1, 5.0, step=0.1, key="h")
    st.slider("Proyeksi sampai tahun", TL, 2070, key="akhir")
    st.button("🎯 Cari parameter paling fit", on_click=aksi_fit, use_container_width=True)
    st.button("↺ Reset", on_click=aksi_reset, use_container_width=True)
    st.caption(f"Kondisi awal: P₀ = {P0:.3f} juta jiwa (tahun {T0})")

r, K, h, akhir = (st.session_state[k] for k in ("r", "K", "h", "akhir"))
t, y = euler_method(model_logistik, T0, P0, h, akhir - T0, (r, K))
mse = hitung_mse(df, t, y)

# ---------- Tampilan utama ----------
st.markdown("""<div class="hero"><h1>MALAYSIA</h1>
<p>POPULATION SIMULATION · MODEL LOGISTIK + METODE EULER</p></div>""",
            unsafe_allow_html=True)

c1, c2, c3, c4 = st.columns(4)
c1.metric("MSE (juta²)", f"{mse:.4f}")
c2.metric("RMSE (juta jiwa)", f"{mse ** 0.5:.3f}")
c3.metric(f"Simulasi {TL}", f"{np.interp(TL, t, y):.2f} jt", f"data {df['juta'].iloc[-1]:.2f} jt", delta_color="off")
c4.metric(f"Proyeksi {akhir}", f"{y[-1]:.2f} jt")

tab1, tab2, tab3, tab4 = st.tabs(["📈 Simulasi", "📉 Error per tahun", "🔬 Pengaruh step size", "🗂️ Data"])

with tab1:
    sim = pd.DataFrame({"year": t, "sim": y})
    x = alt.X("year:Q", title="Tahun", axis=alt.Axis(format="d"))
    garis = alt.Chart(sim).mark_line(color="#ff8a3d", strokeWidth=3).encode(
        x=x, y=alt.Y("sim:Q", title="Populasi (juta jiwa)", scale=alt.Scale(zero=False)),
        tooltip=["year", alt.Tooltip("sim:Q", format=".2f")])
    titik = alt.Chart(df).mark_circle(color="#cfc1ff", size=50).encode(
        x=x, y="juta:Q", tooltip=["year", alt.Tooltip("juta:Q", format=".2f")])
    st.altair_chart((garis + titik).properties(height=420).interactive(), use_container_width=True)
    st.caption("● titik ungu = data asli (DOSM) · garis oranye = simulasi Metode Euler")

with tab2:
    pred = np.interp(df["year"], t, y)
    err = pd.DataFrame({"year": df["year"], "error": pred - df["juta"]})
    st.altair_chart(alt.Chart(err).mark_bar(color="#ff8a3d").encode(
        x=alt.X("year:O", title="Tahun"), y=alt.Y("error:Q", title="Simulasi − Data (juta jiwa)"),
        tooltip=["year", alt.Tooltip("error:Q", format=".3f")]).properties(height=360),
        use_container_width=True)
    st.caption("Nilai positif = simulasi di atas data asli; negatif = di bawah data asli.")

with tab3:
    baris = []
    for hh in [0.1, 0.5, 1.0, 2.0, 5.0]:
        th, yh = euler_method(model_logistik, T0, P0, hh, TL - T0, (r, K))
        selisih = np.abs(yh - eksak(th, T0, P0, r, K)).max()
        baris.append({"h (tahun)": hh, "MSE vs data": round(hitung_mse(df, th, yh), 4),
                      "Error maks vs solusi eksak (juta)": round(float(selisih), 5)})
    st.dataframe(pd.DataFrame(baris), hide_index=True, use_container_width=True)
    st.caption("Semakin kecil h, hasil Euler semakin dekat ke solusi eksak logistik (error ∝ h).")

with tab4:
    st.dataframe(df.rename(columns={"year": "Tahun", "population": "Populasi (ribu jiwa)",
                                    "juta": "Populasi (juta jiwa)"}), hide_index=True, use_container_width=True)
    st.caption("Sumber: DOSM Malaysia (population_state), dijumlahkan seluruh negara bagian; sex=both, age=overall, ethnicity=overall.")
