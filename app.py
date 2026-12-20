from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Orenzo", layout="wide")

# ── Custom CSS (Orenzo Teal Identity + Wide Desktop Layout) ──
st.markdown("""
<style>
    .stApp { background-color: #f3f7f7; }
    .block-container {
        padding-top: 3.8rem;
        padding-bottom: 4rem;
        max-width: 1120px;
    }

    /* Top Header */
    .header-row {
        display: flex; justify-content: space-between; align-items: center;
        margin-bottom: 1.2rem;
    }
    .brand { font-size: 1.65rem; font-weight: 800; color: #0f172a; letter-spacing: -0.5px; }
    .brand span { color: #0d9488; }
    .greeting { font-size: 0.82rem; color: #64748b; text-align: right; }
    .greeting b { color: #0f172a; font-size: 0.98rem; display: block; }

    /* Teal Gradient Hero Card */
    .hero-card {
        background: linear-gradient(135deg, #115e59 0%, #0d9488 55%, #14b8a6 100%);
        color: white; border-radius: 20px; padding: 24px;
        box-shadow: 0 10px 25px rgba(13, 148, 136, 0.25);
        margin-bottom: 16px;
        height: 100%;
    }
    .hero-top { display: flex; justify-content: space-between; align-items: center; font-size: 0.8rem; opacity: 0.92; letter-spacing: 0.5px; }
    .pill { background: rgba(255,255,255,0.22); padding: 4px 12px; border-radius: 99px; font-size: 0.74rem; font-weight: 600; }
    .hero-amount { font-size: 2.35rem; font-weight: 800; margin: 8px 0 14px 0; }
    .bar-bg { background: rgba(255,255,255,0.28); border-radius: 99px; height: 9px; width: 100%; overflow: hidden; }
    .bar-fill { background: linear-gradient(90deg, #99f6e4, #ffffff); height: 100%; border-radius: 99px; }
    .hero-pct { font-size: 0.84rem; margin-top: 8px; opacity: 0.95; font-weight: 600; }
    .hero-stats {
        display: flex; justify-content: space-between;
        background: rgba(0,0,0,0.16); border-radius: 14px;
        padding: 12px 16px; margin-top: 16px;
    }
    .hero-stat small { font-size: 0.68rem; opacity: 0.82; display: block; text-transform: uppercase; letter-spacing: 0.4px; }
    .hero-stat b { font-size: 1rem; }

    /* White Card Style */
    .white-card {
        background: white; border-radius: 16px; padding: 18px 20px;
        box-shadow: 0 2px 10px rgba(15,23,42,0.04);
        border: 1px solid #e2eceb; margin-bottom: 14px;
    }
    .card-title { font-size: 0.92rem; font-weight: 700; color: #0f172a; margin-bottom: 10px; }
    .attn-row { display: flex; justify-content: space-between; align-items: center; }
    .attn-amt { font-size: 1.15rem; font-weight: 800; color: #0f172a; }
    .attn-sub { font-size: 0.8rem; color: #64748b; }
    .attn-link { color: #0f766e; font-weight: 700; font-size: 0.84rem; }

    /* Soft Teal Alert Banner */
    .alert-banner {
        background: #f0fdfa; border: 1px solid #99f6e4;
        border-radius: 16px; padding: 16px 20px;
        display: flex; justify-content: space-between; align-items: center;
        margin-bottom: 14px;
    }
    .alert-title { font-size: 0.92rem; font-weight: 700; color: #134e4a; }
    .alert-sub { font-size: 0.78rem; color: #475569; }
    .alert-btn {
        background: #0d9488; color: white; font-size: 0.78rem;
        font-weight: 700; padding: 8px 16px; border-radius: 99px;
    }

    /* CSS Donut Ring */
    .donut-wrap { display: flex; justify-content: center; padding: 8px 0; }
    .donut {
        width: 112px; height: 112px; border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
    }
    .donut-inner {
        width: 82px; height: 82px; border-radius: 50%; background: white;
        display: flex; align-items: center; justify-content: center;
        font-size: 1.25rem; font-weight: 800; color: #0f172a;
    }

    /* Health Pills */
    .health-pill {
        display: flex; justify-content: space-between; align-items: center;
        background: #f0fdfa; color: #115e59; border-radius: 12px;
        padding: 10px 14px; font-weight: 700; font-size: 0.9rem; margin-bottom: 8px;
    }
    .health-pill.pending { background: #fff7ed; color: #9a3412; }
    .health-pill.overdue { background: #fef2f2; color: #991b1b; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar Upload ──
st.sidebar.header("📂 Upload Client Data")
uploaded_file = st.sidebar.file_uploader("Upload Excel or CSV", type=["csv", "xlsx"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith(".csv") else pd.read_excel(uploaded_file)
else:
    data = [
        {"Shop_No": "G-01", "Tenant": "Sharma Medical", "SqFt": 400, "Monthly_Rent": 25000, "Paid_This_Month": 25000, "Electricity_Due": 3200, "Next_Hike_Date": "2027-01-01"},
        {"Shop_No": "G-02", "Tenant": "Apex Mobile Zone", "SqFt": 300, "Monthly_Rent": 20000, "Paid_This_Month": 10000, "Electricity_Due": 2800, "Next_Hike_Date": "2026-12-01"},
        {"Shop_No": "G-03", "Tenant": "Gupta Sweets", "SqFt": 500, "Monthly_Rent": 35000, "Paid_This_Month": 35000, "Electricity_Due": 8500, "Next_Hike_Date": "2027-03-15"},
        {"Shop_No": "F-01", "Tenant": "CA R.K. Verma Office", "SqFt": 600, "Monthly_Rent": 22000, "Paid_This_Month": 0, "Electricity_Due": 1900, "Next_Hike_Date": "2027-06-01"},
        {"Shop_No": "F-02", "Tenant": "Glow Unisex Salon", "SqFt": 450, "Monthly_Rent": 18000, "Paid_This_Month": 18000, "Electricity_Due": 4100, "Next_Hike_Date": "2026-11-15"},
        {"Shop_No": "F-03", "Tenant": "Bright Coaching Classes", "SqFt": 1000, "Monthly_Rent": 30000, "Paid_This_Month": 25000, "Electricity_Due": 5400, "Next_Hike_Date": "2027-02-01"},
    ]
    df = pd.DataFrame(data)

# ── Audit Math ──
df["Next_Hike_Date"] = pd.to_datetime(df["Next_Hike_Date"]).dt.date
today = date.today()
df["Pending_Rent"] = df["Monthly_Rent"] - df["Paid_This_Month"]
df["Total_Due"] = df["Pending_Rent"] + df["Electricity_Due"]

def get_status(row):
    if row["Next_Hike_Date"] <= today:
        return "Overdue Hike"
    elif row["Pending_Rent"] > 0:
        return "Pending"
    return "Paid"

df["Audit_Status"] = df.apply(get_status, axis=1)

# ── Top Header ──
st.markdown("""
<div class="header-row">
    <div class="brand">oren<span>zo</span></div>
    <div class="greeting">Good Evening, <b>Ank</b></div>
</div>
""", unsafe_allow_html=True)

# ── Filter Dropdowns ──
f1, f2, _ = st.columns([1.2, 1.2, 2])
with f1:
    scope = st.selectbox("Scope", ["All Shops", "Ground Floor (G)", "First Floor (F)"], label_visibility="collapsed")
with f2:
    period = st.selectbox("Period", ["This Month", "Last Month", "This Quarter"], label_visibility="collapsed")

if scope == "Ground Floor (G)":
    df_view = df[df["Shop_No"].str.startswith("G")]
elif scope == "First Floor (F)":
    df_view = df[df["Shop_No"].str.startswith("F")]
else:
    df_view = df

# ── Summary Metrics ──
total_expected = df_view["Monthly_Rent"].sum()
total_collected = df_view["Paid_This_Month"].sum()
total_remaining = df_view["Pending_Rent"].sum()
pct = int(round((total_collected / total_expected) * 100)) if total_expected > 0 else 0
paid_count = (df_view["Audit_Status"] == "Paid").sum()
pending_count = (df_view["Audit_Status"] == "Pending").sum()
overdue_count = (df_view["Audit_Status"] == "Overdue Hike").sum()

# ── Top Grid (Wide Desktop): Hero Card on Left, Alerts on Right ──
left_col, right_col = st.columns([1.3, 1], gap="medium")

with left_col:
    st.markdown(f"""
    <div class="hero-card">
        <div class="hero-top">
            <span>TOTAL COLLECTION</span>
            <span class="pill">{period}</span>
        </div>
        <div class="hero-amount">₹{total_collected:,.0f}</div>
        <div class="bar-bg"><div class="bar-fill" style="width: {pct}%;"></div></div>
        <div class="hero-pct">✅ {pct}% collected</div>
        <div class="hero-stats">
            <div class="hero-stat"><small>Expected</small><b>₹{total_expected:,.0f}</b></div>
            <div class="hero-stat"><small>Remaining</small><b>₹{total_remaining:,.0f}</b></div>
            <div class="hero-stat"><small>Due Date</small><b>05 {today.strftime('%b %Y')}</b></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with right_col:
    st.markdown(f"""
    <div class="white-card">
        <div class="card-title">⚠️ Attention Required</div>
        <div class="attn-row">
            <div>
                <div class="attn-amt">₹{total_remaining:,.0f} Outstanding</div>
                <div class="attn-sub">Pending rent collection ({pending_count + overdue_count} shops)</div>
            </div>
            <div class="attn-link">View Details →</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="alert-banner">
        <div>
            <div class="alert-title">🔔 {overdue_count} rent hike alert{"s" if overdue_count != 1 else ""} pending</div>
            <div class="alert-sub">Lease hike dates have passed and need review.</div>
        </div>
        <div class="alert-btn">Review Now ›</div>
    </div>
    """, unsafe_allow_html=True)

# ── Bottom Grid: Donut Progress + Property Health ──
c1, c2 = st.columns([1, 1.3], gap="medium")
with c1:
    st.markdown(f"""
    <div class="white-card" style="height: 215px;">
        <div class="card-title">Collection Progress 📈</div>
        <div class="donut-wrap">
            <div class="donut" style="background: conic-gradient(#0d9488 0% {pct}%, #e2eceb {pct}% 100%);">
                <div class="donut-inner">{pct}%</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="white-card" style="height: 215px;">
        <div class="card-title">Property Health 💓</div>
        <div class="health-pill"><span>✅ Paid</span><span>{paid_count}</span></div>
        <div class="health-pill pending"><span>⏳ Pending</span><span>{pending_count}</span></div>
        <div class="health-pill overdue"><span>⚠️ Overdue Hike</span><span>{overdue_count}</span></div>
    </div>
    """, unsafe_allow_html=True)

# ── Full Shop Ledger & Download ──
with st.expander("📋 View Full Shop Ledger & Download Report", expanded=True):
    st.dataframe(df_view, use_container_width=True)
    csv_export = df_view.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="⬇️ Download Audit Report (CSV)",
        data=csv_export,
        file_name="orenzo_rental_audit_report.csv",
        mime="text/csv",
    )