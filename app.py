import streamlit as st
import pandas as pd
import filters
import charts

st.set_page_config(page_title="Spotify Hits EDA Dashboard", layout="wide")

# Dataset path (make sure songs_normalize.csv is inside data/ folder)
DATA_PATH = "data/songs_normalize.csv"
DATA_PATH = "songs_normalize.csv"
@st.cache_data
def load_data(path):
    df = pd.read_csv(path, encoding="utf-8-sig")
    df.columns = [c.replace("ï»¿", "").strip() for c in df.columns]
    df = df.drop_duplicates()
    return df

df = load_data(DATA_PATH)

# Dashboard Title & Description
st.title("Spotify Top Hits EDA Dashboard (2000–2019)")
st.write("Explore music trends, genres, artist distributions, and audio correlations with interactive filters.")

# Apply Sidebar Filters
filtered_df = filters.apply_filters(df)

if filtered_df.empty:
    st.warning("No data matches your current filters. Click 'Reset / Clear Filters' in the sidebar.")
    st.stop()

# Identify columns dynamically
num_cols = filtered_df.select_dtypes(include="number").columns.tolist()
cat_cols = [c for c in filtered_df.select_dtypes(include="object").columns if "id" not in c.lower() and "date" not in c.lower()]
date_cols = [c for c in filtered_df.columns if "date" in c.lower() or "year" in c.lower()]

n1 = num_cols[0] if len(num_cols) > 0 else None
n2 = num_cols[1] if len(num_cols) > 1 else n1
c1 = cat_cols[0] if len(cat_cols) > 0 else None
c2 = cat_cols[1] if len(cat_cols) > 1 else c1
d1 = date_cols[0] if date_cols else None

# KPI Cards
k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Records", f"{len(filtered_df):,}")
if n1:
    k2.metric(f"Average {n1}", f"{filtered_df[n1].mean():,.2f}")
    k3.metric(f"Highest {n1}", f"{filtered_df[n1].max():,.2f}")
    k4.metric(f"Lowest {n1}", f"{filtered_df[n1].min():,.2f}")

st.markdown("---")

# Section 1: Category Breakdowns
st.header("1. Category Breakdowns")
col1, col2 = st.columns(2)
with col1:
    if c1:
        st.pyplot(charts.pie_chart(filtered_df, c1))
with col2:
    if c1 and n1:
        st.pyplot(charts.bar_chart(filtered_df, c1, n1))

# Section 2: Time Trends
if d1 and n1:
    st.header("2. Time Trends")
    col3, col4 = st.columns(2)
    with col3:
        st.pyplot(charts.line_chart(filtered_df, d1, n1))
    with col4:
        st.pyplot(charts.area_chart(filtered_df, d1, n1))

# Section 3: Distributions & Correlations
st.header("3. Distributions & Correlations")
col5, col6 = st.columns(2)
with col5:
    if n1:
        st.pyplot(charts.histogram(filtered_df, n1))
with col6:
    if n1 and n2:
        st.pyplot(charts.scatter_plot(filtered_df, n1, n2))

col7, col8 = st.columns(2)
with col7:
    if c1 and n1:
        st.pyplot(charts.box_plot(filtered_df, c1, n1))
with col8:
    st.pyplot(charts.heatmap(filtered_df))

col9, col10 = st.columns(2)
with col9:
    if c2:
        st.pyplot(charts.count_plot(filtered_df, c2))
with col10:
    if c2 and n1:
        st.pyplot(charts.violin_plot(filtered_df, c2, n1))

# Data Preview Table
st.markdown("---")
st.header("Filtered Dataset Preview")
st.dataframe(filtered_df.head(50), use_container_width=True)
