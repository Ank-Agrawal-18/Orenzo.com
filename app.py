from datetime import date
import pandas as pd
import base64
import streamlit as st

st.set_page_config(page_title="Orenzo", layout="wide", initial_sidebar_state="auto")

# ── Session State ──
if "active_tab" not in st.session_state:
    st.session_state["active_tab"] = "Overview"
if "ledger_filter" not in st.session_state:
    st.session_state["ledger_filter"] = "All"

def set_tab(tab_name):
    st.session_state["active_tab"] = tab_name
    if tab_name == "Overview":
        st.session_state["ledger_filter"] = "All"

def set_filter(filter_name):
    st.session_state["ledger_filter"] = filter_name

# ── Custom CSS (HTML Preview Layout + Orenzo Teal Identity) ──
st.markdown("""
<style>
    :root {
        --teal-dark: #115e59;
        --teal: #0d9488;
        --teal-bright: #14b8a6;
        --teal-soft: #f0fdfa;
        --teal-border: #99f6e4;
        --bg: #f3f7f7;
        --text: #0f172a;
        --muted: #64748b;
        --line: #e2eceb;
        --green: #0f766e;
        --red: #d64c55;
        --amber: #b7791f;
    }

    /* Force Light Theme Canvas & Sidebar */
    .stApp { background-color: var(--bg); color: var(--text); }
    section[data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid var(--line);
    }
    section[data-testid="stSidebar"] * { color: var(--text); }
    /* Hide/shrink the broad default Streamlit top header bar */
    header[data-testid="stHeader"] {
        background: transparent;
        height: 2.2rem;
    }
    .block-container {
        padding-top: 2.8rem;
        padding-bottom: 3rem;
        max-width: 1380px;
    }
    }

    /* Sidebar Brand */
    .side-brand {
        display: flex; align-items: center; gap: 10px;
        padding: 4px 4px 20px 4px;
        font-weight: 800; font-size: 1.35rem; letter-spacing: 0.5px;
        color: var(--text);
    }
    .side-mark {
        width: 34px; height: 34px;
        border: 3px solid var(--teal);
        border-radius: 10px;
        display: grid; place-items: center;
        color: var(--teal); font-weight: 800; font-size: 1rem;
    }
    .side-brand span { color: var(--teal); }
    .nav-label {
        font-size: 10px; font-weight: 700; letter-spacing: 1.4px;
        color: #94a3b8; margin: 12px 0 8px 4px;
    }

    /* Sidebar Nav Buttons */
    section[data-testid="stSidebar"] div.stButton > button {
        width: 100%;
        background: transparent;
        color: #475569;
        border: none;
        border-radius: 10px;
        padding: 10px 12px;
        font-size: 0.88rem;
        font-weight: 600;
        text-align: left;
        justify-content: flex-start;
        box-shadow: none;
    }
    section[data-testid="stSidebar"] div.stButton > button:hover {
        background: var(--teal-soft);
        color: var(--teal-dark);
    }

    /* Help Card in Sidebar */
    .side-help {
        background: var(--teal-soft);
        border: 1px solid var(--teal-border);
        padding: 14px; border-radius: 13px;
        font-size: 12px; color: #475569; line-height: 1.5;
        margin-top: 20px;
    }
    .side-help strong { display: block; color: var(--teal-dark); margin-bottom: 4px; }

    /* Welcome Header */
    .welcome-row {
        display: flex; justify-content: space-between; align-items: flex-end;
        margin: 8px 0 22px 0;
    }
    .eyebrow {
        font-size: 11px; color: var(--teal); font-weight: 700;
        letter-spacing: 1.1px; text-transform: uppercase;
    }
    .welcome-h1 {
        font-size: 1.85rem; font-weight: 800; color: var(--text);
        margin: 4px 0 2px 0; letter-spacing: -0.6px;
    }
    .welcome-sub { font-size: 0.88rem; color: var(--muted); }
    .date-pill {
        border: 1px solid var(--line); background: white;
        border-radius: 10px; padding: 9px 14px;
        color: #475569; font-size: 0.8rem; font-weight: 600;
        white-space: nowrap;
    }

    /* 4 KPI Cards */
    .kpi-card {
        background: #ffffff;
        border: 1px solid var(--line);
        border-radius: 14px;
        padding: 18px 19px;
        box-shadow: 0 2px 8px rgba(15,23,42,0.03);
        height: 100%;
    }
    .kpi-top {
        display: flex; justify-content: space-between; align-items: center;
        color: var(--muted); font-size: 0.8rem; font-weight: 600;
    }
    .kpi-icon {
        width: 34px; height: 34px; border-radius: 10px;
        display: grid; place-items: center;
        background: var(--teal-soft); color: var(--teal);
        font-size: 1rem; font-weight: 700;
    }
    .kpi-icon.red { background: #fff0f0; color: var(--red); }
    .kpi-icon.amber { background: #fff6e8; color: var(--amber); }
    .kpi-val {
        font-size: 1.7rem; font-weight: 800; color: var(--text);
        margin: 12px 0 4px 0; letter-spacing: -0.6px;
    }
    .kpi-val.teal { color: var(--teal-dark); }
    .kpi-val.red { color: var(--red); }
    .kpi-hint { font-size: 0.74rem; color: var(--muted); }

    /* Content Panels */
    .panel {
        background: #ffffff;
        border: 1px solid var(--line);
        border-radius: 14px;
        padding: 20px;
        box-shadow: 0 2px 8px rgba(15,23,42,0.03);
        margin-bottom: 14px;
    }
    .panel h3 { font-size: 0.95rem; font-weight: 700; margin: 0 0 2px 0; color: var(--text); }
    .panel small { color: var(--muted); font-size: 0.75rem; }

    /* Progress Bar */
    .prog-row {
        display: flex; justify-content: space-between;
        font-size: 0.8rem; margin: 14px 0 8px 0; color: var(--text);
    }
    .bar-bg { height: 9px; background: #e2eceb; border-radius: 20px; overflow: hidden; }
    .bar-fill {
        height: 100%; border-radius: 20px;
        background: linear-gradient(90deg, var(--teal-dark), var(--teal-bright));
    }
    .legend { display: flex; gap: 16px; margin-top: 12px; font-size: 0.74rem; color: var(--muted); }
    .dot { display: inline-block; width: 7px; height: 7px; border-radius: 50%; margin-right: 5px; background: var(--teal); }
    .dot.gray { background: #cbd5e1; }
    .prog-foot {
        border-top: 1px solid var(--line); margin-top: 16px; padding-top: 12px;
        display: flex; justify-content: space-between; font-size: 0.78rem;
    }

    /* Main Action Buttons (Orenzo Teal) */
    div.stButton > button {
        background-color: var(--teal);
        color: white;
        border: none;
        border-radius: 10px;
        font-weight: 600;
        font-size: 0.8rem;
        padding: 0.55rem 0.9rem;
        white-space: nowrap;
        width: 100%;
    }
    div.stButton > button:hover {
        background-color: var(--teal-dark);
        color: white;
    }

    /* Status Pill Table */
    .table-wrap { overflow-x: auto; }
    table.orenzo-table {
        width: 100%; border-collapse: collapse; min-width: 600px;
        font-size: 0.82rem; color: var(--text);
    }
    table.orenzo-table th {
        text-align: left; color: #94a3b8; font-size: 0.68rem;
        text-transform: uppercase; letter-spacing: 0.7px;
        padding: 11px 10px; border-bottom: 1px solid var(--line);
    }
    table.orenzo-table td {
        padding: 13px 10px; border-bottom: 1px solid #f1f5f9; vertical-align: middle;
    }
    table.orenzo-table tr:last-child td { border-bottom: none; }
    .tenant-cell { display: flex; align-items: center; gap: 10px; font-weight: 650; }
    .mini-avatar {
        width: 30px; height: 30px; border-radius: 50%;
        background: var(--teal-soft); color: var(--teal-dark);
        display: grid; place-items: center;
        font-size: 0.7rem; font-weight: 800;
    }
    .status-pill {
        padding: 4px 10px; border-radius: 99px; font-size: 0.7rem; font-weight: 700;
        display: inline-block; white-space: nowrap;
    }
    .status-paid { background: #e6f7f4; color: #0f766e; }
    .status-pending { background: #fff0f0; color: #d64c55; }
    .status-overdue { background: #fff6e8; color: #b7791f; }

    .foot {
        font-size: 0.72rem; color: #94a3b8; text-align: center;
        padding: 20px 0 6px 0;
    }
    [data-testid="StyledFullScreenButton"] {
        display: none !important;
    }
    /* Mobile Responsive Tweaks */
    @media (max-width: 768px) {
        .block-container {
            padding-top: 3.2rem !important;
            padding-left: 0.75rem !important;
            padding-right: 0.75rem !important;
            padding-bottom: 5.5rem !important; /* Extra room so the floating bar doesn't hide the last table row */
        }
        .table-wrap {
            overflow-x: auto !important;
            -webkit-overflow-scrolling: touch;
        }
        .orenzo-table th, .orenzo-table td {
            white-space: nowrap;
            padding: 10px 12px !important;
            font-size: 0.85rem !important;
        }

        /* 2x2 grid for the 4 KPI cards (Rent collected, Pending, Total units, Hike alerts) */
        [data-testid="stHorizontalBlock"]:not(:has(button)) {
            display: grid !important;
            grid-template-columns: 1fr 1fr !important;
            gap: 10px !important;
        }
        [data-testid="stHorizontalBlock"]:not(:has(button)) > div {
            width: 100% !important;
            min-width: 0 !important;
        }

        /* Floating bottom Quick Actions bar */
        [data-testid="stHorizontalBlock"]:has(button) {
            position: fixed !important;
            bottom: 0 !important;
            left: 0 !important;
            right: 0 !important;
            z-index: 9999 !important;
            display: grid !important;
            grid-template-columns: repeat(4, 1fr) !important;
            gap: 6px !important;
            background: rgba(255, 255, 255, 0.96) !important;
            backdrop-filter: blur(8px) !important;
            padding: 10px 10px 14px 10px !important;
            border-top: 1px solid #e2e8f0 !important;
            box-shadow: 0 -4px 16px rgba(15, 23, 42, 0.08) !important;
            margin: 0 !important;
        }
        [data-testid="stHorizontalBlock"]:has(button) > div {
            width: 100% !important;
            flex: unset !important;
            min-width: 0 !important;
        }
        [data-testid="stHorizontalBlock"]:has(button) button {
            width: 100% !important;
            padding: 8px 4px !important;
            font-size: 0.78rem !important;
            white-space: nowrap !important;
            justify-content: center !important;
        }
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ──
with st.sidebar:
    l_col1, l_col2 = st.columns([1, 2.5])
    with l_col1:
       with open("Logo.jpeg", "rb") as f:
        logo_b64 = base64.b64encode(f.read()).decode()
    st.markdown(f'<div style="display:flex;align-items:center;gap:10px;padding:4px 4px 16px 4px;"><img src="data:image/jpeg;base64,{logo_b64}" width="38" style="border-radius:8px;"><span style="font-weight:800;font-size:1.35rem;color:#0f172a;">oren<span style="color:#0d9488;">zo</span></span></div>', unsafe_allow_html=True)
    st.markdown('<div class="nav-label">WORKSPACE</div>', unsafe_allow_html=True)

    st.button("▦  Overview", on_click=set_tab, args=("Overview",), key="nav_overview")
    st.button("⌂  Properties", on_click=set_tab, args=("Properties",), key="nav_props")
    st.button("♙  Tenants", on_click=set_tab, args=("Tenants",), key="nav_tenants")
    st.button("₹  Rent collection", on_click=set_tab, args=("Rent collection",), key="nav_rent")
    st.button("🔔  Reminders", on_click=set_tab, args=("Reminders",), key="nav_reminders")
    st.button("▤  Reports", on_click=set_tab, args=("Reports",), key="nav_reports")

    st.markdown('<div class="nav-label" style="margin-top:20px;">DATA UPLOAD</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload Excel or CSV", type=["csv", "xlsx"], label_visibility="collapsed")

    st.markdown("""
    <div class="side-help">
        <strong>Need a hand?</strong>
        Keep your commercial leasing &amp; rent audits simple. Upload a sheet above anytime.
    </div>
    """, unsafe_allow_html=True)

# ── Data Loading ──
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

# ── Top Search Bar ──
top_l, top_r = st.columns([2.4, 1])
with top_l:
    search_query = st.text_input("Search", placeholder="⌕  Search tenants, shops...", label_visibility="collapsed")
with top_r:
    st.markdown(f"""
    <div style="display:flex;justify-content:flex-end;align-items:center;gap:10px;padding-top:4px;">
        <span style="font-size:0.8rem;font-weight:700;color:#0f172a;">Ank Agrawal</span>
        <div style="width:34px;height:34px;border-radius:50%;background:#f0fdfa;color:#0d9488;
                    border:1px solid #99f6e4;display:grid;place-items:center;font-size:0.76rem;font-weight:800;">AA</div>
    </div>
    """, unsafe_allow_html=True)

# ── Apply Search Filter ──
df_view = df.copy()
if search_query:
    mask = (
        df_view["Tenant"].str.contains(search_query, case=False, na=False)
        | df_view["Shop_No"].str.contains(search_query, case=False, na=False)
    )
    df_view = df_view[mask]

# ── Summary Numbers ──
total_expected = df_view["Monthly_Rent"].sum()
total_collected = df_view["Paid_This_Month"].sum()
total_remaining = df_view["Pending_Rent"].sum()
pct = int(round((total_collected / total_expected) * 100)) if total_expected > 0 else 0
total_shops = len(df_view)
paid_count = int((df_view["Audit_Status"] == "Paid").sum())
pending_count = int((df_view["Audit_Status"] == "Pending").sum())
overdue_count = int((df_view["Audit_Status"] == "Overdue Hike").sum())

# ── Welcome Header ──
active_tab = st.session_state["active_tab"]
heading_text = "Good evening 👋" if active_tab == "Overview" else active_tab
st.markdown(f"""
<div class="welcome-row">
    <div>
        <div class="eyebrow">{active_tab.upper()}</div>
        <div class="welcome-h1">{heading_text}</div>
        <div class="welcome-sub">Here's what's happening with your commercial spaces today.</div>
    </div>
    <div class="date-pill">▣ &nbsp; {today.strftime('%B %Y')}</div>
</div>
""", unsafe_allow_html=True)

# ── 4 KPI Cards ──
k1, k2, k3, k4 = st.columns(4, gap="small")
with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">Rent collected <span class="kpi-icon">↗</span></div>
        <div class="kpi-val teal">₹{total_collected:,.0f}</div>
        <div class="kpi-hint">This month · {pct}% collected</div>
    </div>
    """, unsafe_allow_html=True)
with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">Pending rent <span class="kpi-icon red">⌛</span></div>
        <div class="kpi-val red">₹{total_remaining:,.0f}</div>
        <div class="kpi-hint">{pending_count + overdue_count} shops need follow-up</div>
    </div>
    """, unsafe_allow_html=True)
with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">Total units <span class="kpi-icon">⌂</span></div>
        <div class="kpi-val">{total_shops}</div>
        <div class="kpi-hint">{paid_count} fully paid this month</div>
    </div>
    """, unsafe_allow_html=True)
with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-top">Hike alerts <span class="kpi-icon amber">🔔</span></div>
        <div class="kpi-val">{overdue_count}</div>
        <div class="kpi-hint">Lease hikes overdue</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

# ── Middle Grid: Quick Actions + Monthly Collection ──
g1, g2 = st.columns([1.45, 1], gap="medium")
with g1:
    st.markdown("""
    <div class="panel">
        <h3>Quick actions</h3>
        <small>Filter your ledger in one click</small>
    </div>
    """, unsafe_allow_html=True)
    qa1, qa2, qa3, qa4 = st.columns(4, gap="small")
with qa1:
    st.button("All Shops", on_click=set_filter, args=("All",), key="qa_all")
with qa2:
    st.button("Pending", on_click=set_filter, args=("Outstanding",), key="qa_pending")
with qa3:
    st.button("Alerts", on_click=set_filter, args=("Overdue Hike",), key="qa_overdue")
with qa4:
    st.button("Paid", on_click=set_filter, args=("Paid",), key="qa_paid")

with g2:
    st.markdown(f"""
    <div class="panel">
        <div style="display:flex;justify-content:space-between;align-items:center;">
            <h3>Monthly collection</h3>
            <small>{today.strftime('%B')}</small>
        </div>
        <div class="prog-row">
            <span>Collected</span>
            <strong>₹{total_collected:,.0f} / ₹{total_expected:,.0f}</strong>
        </div>
        <div class="bar-bg"><div class="bar-fill" style="width:{pct}%;"></div></div>
        <div class="legend">
            <span><i class="dot"></i>Received {pct}%</span>
            <span><i class="dot gray"></i>Pending {100 - pct}%</span>
        </div>
        <div class="prog-foot">
            <span style="color:#64748b;">Next due date</span>
            <strong>{pending_count + overdue_count} shops · 05 {today.strftime('%b')}</strong>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ── Filtered Rent Status Table (Matches Preview Style) ──
active_filter = st.session_state["ledger_filter"]
if active_filter == "Outstanding":
    table_df = df_view[df_view["Pending_Rent"] > 0]
    subtitle = "Showing shops with pending rent"
elif active_filter == "Overdue Hike":
    table_df = df_view[df_view["Audit_Status"] == "Overdue Hike"]
    subtitle = "Showing leases with overdue rent hikes"
elif active_filter == "Paid":
    table_df = df_view[df_view["Audit_Status"] == "Paid"]
    subtitle = "Showing fully paid shops"
else:
    table_df = df_view
    subtitle = "Track who has paid and who hasn't"

def initials(name):
    parts = [p for p in str(name).split() if p]
    return (parts[0][0] + (parts[1][0] if len(parts) > 1 else "")).upper() if parts else "?"

rows_html = ""
for _, r in table_df.iterrows():
    status = r["Audit_Status"]
    if status == "Paid":
        pill_cls = "status-paid"
    elif status == "Overdue Hike":
        pill_cls = "status-overdue"
    else:
        pill_cls = "status-pending"
    rows_html += f'<tr><td><div class="tenant-cell"><span class="mini-avatar">{initials(r["Tenant"])}</span>{r["Tenant"]}</div></td><td>{r["Shop_No"]} · {r["SqFt"]} sq ft</td><td>₹{r["Monthly_Rent"]:,.0f}</td><td>₹{r["Pending_Rent"]:,.0f}</td><td>{r["Next_Hike_Date"].strftime("%d %b %Y")}</td><td><span class="status-pill {pill_cls}">{status}</span></td></tr>'

st.markdown(f'<div class="panel"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;"><div><h3>Recent rent status</h3><small>{subtitle}</small></div></div><div class="table-wrap"><table class="orenzo-table"><thead><tr><th>Tenant</th><th>Unit</th><th>Monthly Rent</th><th>Pending</th><th>Next Hike</th><th>Status</th></tr></thead><tbody>{rows_html if rows_html else "<tr><td colspan=6 style=text-align:center;color:#94a3b8;padding:24px;>No matching shops found.</td></tr>"}</tbody></table></div></div>', unsafe_allow_html=True)

# ── Export Row ──
csv_export = table_df.to_csv(index=False).encode("utf-8-sig")
_, dl_col = st.columns([3, 1])
with dl_col:
    st.download_button(
        label="⬇️ Download Report (CSV)",
        data=csv_export,
        file_name="orenzo_report.csv",
        mime="text/csv",
    )

st.markdown('<div class="foot">ORENZO · Commercial leasing &amp; rent analytics · Sample demo data</div>', unsafe_allow_html=True)
