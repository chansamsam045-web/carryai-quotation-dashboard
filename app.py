import streamlit as st
import pandas as pd
from datetime import datetime
from streamlit_gsheets import GSheetsConnection

st.set_page_config(
    page_title="Project Control Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Project Control Dashboard")
st.caption("Design → Develop → Deploy + Vendor Payment｜最後更新：" + datetime.now().strftime("%Y-%m-%d %H:%M"))

# Google Sheet URL（已設為任何人可查看）
SPREADSHEET_URL = "https://docs.google.com/spreadsheets/d/1ucqCXZDlmAQwHzbWk-acrVHXKETSJG4i65RQ51Ml-hg/edit"

conn = st.connection("gsheets", type=GSheetsConnection)

@st.cache_data(ttl=300)
def load_sheet(worksheet_name):
    try:
        df = conn.read(spreadsheet=SPREADSHEET_URL, worksheet=worksheet_name)
        return df
    except Exception as e:
        st.error(f"讀取 {worksheet_name} 失敗：{e}")
        return pd.DataFrame()

# Tabs
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "1. Project Overview",
    "2. Scope & Quotation",
    "3. Development Progress",
    "4. Testing & Commissioning",
    "5. Deployment & Handover",
    "6. Vendor Payment"
])

with tab1:
    st.subheader("Project Overview")
    df = load_sheet("1. Project Overview")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab2:
    st.subheader("Scope & Quotation")
    df = load_sheet("2. Scope & Quotation")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab3:
    st.subheader("Development Progress")
    df = load_sheet("3. Development Progress")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab4:
    st.subheader("Testing & Commissioning")
    df = load_sheet("4. Testing & Commissioning")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab5:
    st.subheader("Deployment & Handover")
    df = load_sheet("5. Deployment & Handover")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暫無資料")

with tab6:
    st.subheader("Vendor Payment")
    df = load_sheet("6. Vendor Payment")
    if not df.empty:
        st.dataframe(df, use_container_width=True, hide_index=True)
        # 簡單付款統計
        if "Payment Status" in df.columns and "Amount (HKD)" in df.columns:
            paid = df[df["Payment Status"] == "Paid"]["Amount (HKD)"].sum()
            pending = df[df["Payment Status"] == "Pending"]["Amount (HKD)"].sum()
            col1, col2 = st.columns(2)
            col1.metric("已付金額", f"HKD {paid:,.0f}")
            col2.metric("未付金額", f"HKD {pending:,.0f}")
    else:
        st.info("暫無資料")

st.sidebar.info("資料來源：Google Sheet（每 5 分鐘自動更新）\n\n修改 Sheet 後，Dashboard 會自動反映。")
st.caption("Dashboard by Grok | 資料自動從 Google Sheet 讀取")
