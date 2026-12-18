import streamlit as st
import pandas as pd
from datetime import datetime
import json

st.set_page_config(
    page_title="CarryAI Quotation Progress Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CarryAI Quotation Request 進度 Dashboard")
st.caption("即時監督報價請求進度｜更新時間：" + datetime.now().strftime("%Y-%m-%d %H:%M"))

# 範例資料（之後可換成真實資料）
SAMPLE_DATA = [
    {
        "id": 3,
        "project": "STKCP & Associated Works — AI Video Analytic System for Escalator Monitoring",
        "status": "accepted",
        "currency": "HKD",
        "item_count": 19,
        "created_at": "2026-12-07 11:58:53",
        "updated_at": "2026-12-11 17:03:35",
        "admin_note": "How many actual cameras are need?",
        "quotation_url": "https://invoice-generator.carryai.co/doc/92c62f69-0775-4ed0-b421-ac5df2cd6a8a",
        "quotation_doc_no": "20261211-1703",
        "notes_summary": "AI Video Analytics for Escalator Monitoring (Samson Software Scope)"
    },
    {
        "id": 2,
        "project": "Direct API Integration for AI Safety Portal (aisafety.rec-gt.com)",
        "status": "accepted",
        "currency": "HKD",
        "item_count": 3,
        "created_at": "2026-12-03 18:36:31",
        "updated_at": "2026-12-03 18:36:31",
        "admin_note": "",
        "quotation_url": None,
        "quotation_doc_no": None,
        "notes_summary": "API Integration for AI Safety Portal"
    },
    {
        "id": 1,
        "project": "Fall Object Camera API",
        "status": "new",
        "currency": "HKD",
        "item_count": 1,
        "created_at": "2026-11-23 13:01:16",
        "updated_at": "2026-11-23 13:01:16",
        "admin_note": "",
        "quotation_url": None,
        "quotation_doc_no": None,
        "notes_summary": "Quotation request for Fall Object Camera API"
    }
]

def process_data(raw_data):
    df = pd.DataFrame(raw_data)
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["days_open"] = (datetime.now() - df["created_at"]).dt.days
    
    progress_map = {"new": 20, "reviewing": 50, "accepted": 100, "rejected": 0}
    df["progress_pct"] = df["status"].map(progress_map).fillna(0)
    
    status_color = {
        "new": "🔵 New",
        "reviewing": "🟡 Reviewing",
        "accepted": "🟢 Accepted",
        "rejected": "🔴 Rejected"
    }
    df["status_display"] = df["status"].map(status_color)
    return df

df = process_data(SAMPLE_DATA)

# Sidebar 篩選
st.sidebar.header("篩選條件")
status_filter = st.sidebar.multiselect(
    "狀態",
    options=["new", "reviewing", "accepted", "rejected"],
    default=["new", "reviewing", "accepted"]
)

df_filtered = df[df["status"].isin(status_filter)] if status_filter else df

# 統計卡片
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("總請求數", len(df))
with col2:
    st.metric("進行中 (New/Reviewing)", len(df[df["status"].isin(["new", "reviewing"])]))
with col3:
    st.metric("已接受", len(df[df["status"] == "accepted"]))
with col4:
    st.metric("平均開咗日數", f"{df['days_open'].mean():.1f} 日")

st.divider()

# 進度表
st.subheader("📋 進度表")

display_cols = ["id", "project", "status_display", "progress_pct", "days_open", "item_count", "created_at", "quotation_url", "admin_note"]
df_display = df_filtered[display_cols].copy()
df_display.columns = ["ID", "項目名稱", "狀態", "進度 %", "開咗幾多日", "項目數", "建立日期", "報價連結", "Admin Note"]

st.dataframe(
    df_display,
    use_container_width=True,
    hide_index=True,
    column_config={
        "進度 %": st.column_config.ProgressColumn("進度 %", format="%d%%", min_value=0, max_value=100),
        "報價連結": st.column_config.LinkColumn("報價連結"),
        "建立日期": st.column_config.DatetimeColumn("建立日期", format="YYYY-MM-DD"),
    }
)

# 詳細資料
st.subheader("🔍 詳細資料")
for _, row in df_filtered.iterrows():
    with st.expander(f"#{row['id']}  |  {row['project'][:60]}...  |  {row['status_display']}"):
        c1, c2 = st.columns(2)
        with c1:
            st.write(f"**狀態：** {row['status_display']}")
            st.write(f"**進度：** {row['progress_pct']}%")
            st.write(f"**開咗：** {row['days_open']} 日")
            st.write(f"**項目數：** {row['item_count']}")
        with c2:
            st.write(f"**建立時間：** {row['created_at']}")
            if row["quotation_url"]:
                st.write(f"**報價：** [{row['quotation_doc_no']}]({row['quotation_url']})")
            else:
                st.write("**報價：** 尚未發出")
        if row["admin_note"]:
            st.info(f"**Admin Note：** {row['admin_note']}")
        st.write(f"**Notes 摘要：** {row['notes_summary']}")

st.caption("Dashboard by Grok | 資料來源：CarryAI Quotation Request")
