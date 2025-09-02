import streamlit as st
import pandas as pd
import altair as alt

# Load data
df = pd.read_csv("usb_log.csv", parse_dates=["Time"])

# Page config
st.set_page_config(page_title="USB Centralized Monitoring System", layout="wide")

# Title
st.markdown(
    """
    <h1 style="text-align:center; color:white; background: linear-gradient(90deg, #0ea5e9, #3b82f6);
    padding:15px; border-radius:12px; font-size:30px;">
    🔒 USB Centralized Monitoring System
    </h1>
    """,
    unsafe_allow_html=True
)

# Filters
col1, col2 = st.columns([1, 1])
with col1:
    event_filter = st.selectbox("🔍 Filter by Event", options=["All"] + df["Event"].unique().tolist())
with col2:
    drive_filter = st.selectbox("💾 Filter by Drive", options=["All"] + df["Drive"].unique().tolist())

# Apply filters
filtered_df = df.copy()
if event_filter != "All":
    filtered_df = filtered_df[filtered_df["Event"] == event_filter]
if drive_filter != "All":
    filtered_df = filtered_df[filtered_df["Drive"] == drive_filter]

# ✅ Stats Cards
total_events = len(df)
inserted = len(df[df["Event"].str.contains("Insert", case=False)])
removed = len(df[df["Event"].str.contains("Remove", case=False)])

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(
        f"""
        <div style="background:#22c55e; padding:25px; border-radius:15px; text-align:center; color:white;
        box-shadow:0 4px 12px rgba(0,0,0,0.2); transition:0.3s;">
            <h2 style="margin:0;">{total_events}</h2>
            <p style="margin:0; font-size:16px;">Total Events</p>
        </div>
        """, unsafe_allow_html=True)
with c2:
    st.markdown(
        f"""
        <div style="background:#3b82f6; padding:25px; border-radius:15px; text-align:center; color:white;
        box-shadow:0 4px 12px rgba(0,0,0,0.2); transition:0.3s;">
            <h2 style="margin:0;">{inserted}</h2>
            <p style="margin:0; font-size:16px;">Inserted Devices</p>
        </div>
        """, unsafe_allow_html=True)
with c3:
    st.markdown(
        f"""
        <div style="background:#ef4444; padding:25px; border-radius:15px; text-align:center; color:white;
        box-shadow:0 4px 12px rgba(0,0,0,0.2); transition:0.3s;">
            <h2 style="margin:0;">{removed}</h2>
            <p style="margin:0; font-size:16px;">Removed Devices</p>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ✅ Layout: Logs + Chart
left, right = st.columns([1.1, 2])

with left:
    st.markdown("### 📑 Logs (Filtered)")
    st.dataframe(filtered_df, use_container_width=True, height=420)

with right:
    st.markdown("### 📊 Event Trends")
    if not filtered_df.empty:
        # Prepare time-based counts
        df_chart = filtered_df.set_index("Time").groupby("Event").resample("1Min").size().reset_index(name="Count")

        # Interactive Altair Chart
        chart = (
            alt.Chart(df_chart)
            .mark_line(point=True)
            .encode(
                x=alt.X("Time:T", title="Time"),
                y=alt.Y("Count:Q", title="Event Count"),
                color=alt.Color("Event:N", scale=alt.Scale(scheme="category10")),
                tooltip=["Time:T", "Event:N", "Count:Q"]
            )
            .properties(width="container", height=400)
            .interactive()
        )
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("⚠️ No data to display for the selected filters.")

# ✅ Footer
st.markdown(
    """
    <div style="text-align:center; margin-top:30px; padding:12px; font-size:14px;
    background: linear-gradient(90deg,#3b82f6,#0ea5e9); color:white; border-radius:10px;">
    USB Centralized Monitoring System • Powered by Streamlit •🎨
    </div>
    """,
    unsafe_allow_html=True
)
