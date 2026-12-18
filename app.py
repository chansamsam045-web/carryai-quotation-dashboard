import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Project Control Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Project Control Dashboard")
st.caption("Design → Develop → Deploy + Vendor Payment｜最後更新：" + datetime.now().strftime("%Y-%m-%d %H:%M"))

SPREADSHEET_ID = "1ucqCXZDlmAQwHzbWk-acrVHXKETSJG4i65RQ51Ml-hg"

SHEET_GIDS = {
    "Project_Overview": 0,
    "Scope_Quotation": 26976389,
    "Development_Progress": 838671778,
    "Testing_Commissioning": 1781650668,
    "Deployment_Handover": 324641512,
    "Vendor_Payment": 2001104631,
}

@st.cache_data(ttl=300)
def load_sheet(sheet_name: str):
    gid = SHEET_GIDS.get(sheet_name)
    if gid is None:
        st.error(f"Unknown sheet: {sheet_name}")
        return pd.DataFrame()
    url = f"https://docs.google.com/spreadsheets/d/{SPREADSHEET_ID}/export?format=csv&gid={gid}"
    try:
        df = pd.read_csv(url)
        df = df.dropna(how="all")
        return df
    except Exception as e:
        st.error(f"讀取 {sheet_name} 失敗：{e}")
        return pd.DataFrame()

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "Project Overview",
    "Scope & Quotation",
    "Development Progress",
    "Testing & Commissioning",
    "Deployment & Handover",
    "Vendor Payment"
])

with tab1:
    st.subheader("Project Overview")
    df = load_sheet("Project_Overview")
    if not df.empty:
        # Card layout
        cols = st.columns(3)
        for idx, row in df.iterrows():
            with cols[idx % 3]:
                project_name = row.get("Project Name", "Unnamed Project")
                client = row.get("Client", "-")
                vendor = row.get("Vendor", "-")
                status = row.get("Project Status", "-")
                
                with st.container(border=True):
                    st.markdown(f"### {project_name}")
                    st.write(f"**Client:** {client}")
                    st.write(f"**Vendor:** {vendor}")
                    st.write(f"**Status:** {status}")
                    
                    with st.expander("查看詳細"):
                        for col in df.columns:
                            val = row.get(col, "-")
                            if pd.notna(val):
                                st.write(f"**{col}:** {val}")
    else:
        st.info("暫無資料")

with tab2:
    st.subheader("Scope & Quotation")
    df = load_sheet("Scope_Quotation")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab3:
    st.subheader("Development Progress")
    df = load_sheet("Development_Progress")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab4:
    st.subheader("Testing & Commissioning")
    df = load_sheet("Testing_Commissioning")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab5:
    st.subheader("Deployment & Handover")
    df = load_sheet("Deployment_Handover")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab6:
    st.subheader("Vendor Payment")
    df = load_sheet("Vendor_Payment")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
        if "Payment Status" in df.columns and "Amount (HKD)" in df.columns:
            try:
                paid = pd.to_numeric(df[df["Payment Status"] == "Paid"]["Amount (HKD)"], errors="coerce").sum()
                pending = pd.to_numeric(df[df["Payment Status"] == "Pending"]["Amount (HKD)"], errors="coerce").sum()
                col1, col2 = st.columns(2)
                col1.metric("已付金額", f"HKD {paid:,.0f}")
                col2.metric("未付金額", f"HKD {pending:,.0f}")
            except:
                pass
    else:
        st.info("暫無資料")

st.sidebar.info("資料來源：Google Sheet（每 5 分鐘自動更新）\n\n修改 Sheet 後，Dashboard 會自動反映。")
st.caption("Dashboard by Grok | 資料自動從 Google Sheet 讀取")
