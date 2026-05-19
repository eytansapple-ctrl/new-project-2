import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="דשבורד אינטראקטיבי", layout="wide")

st.title("דשבורד אינטראקטיבי")

# יצירת נתונים לדוגמה
@st.cache_data
def load_data(size=100):
    np.random.seed(42)
    data = pd.DataFrame({
        "תאריך": pd.date_range("2023-01-01", periods=size, freq="D"),
        "קטגוריה": np.random.choice(['A', 'B', 'C'], size),
        "ערך": np.random.randn(size).cumsum() + 20,
        "סכום": np.random.randint(1, 100, size)
    })
    return data

df = load_data()

# סיידבר לפילטרים
st.sidebar.header("פילטרים")
cat_filter = st.sidebar.multiselect("בחר קטגוריות", options=df["קטגוריה"].unique(), default=df["קטגוריה"].unique())
date_range = st.sidebar.date_input(
    "טווח תאריכים",
    [df["תאריך"].min(), df["תאריך"].max()],
    min_value=df["תאריך"].min(),
    max_value=df["תאריך"].max()
)

# פילטור הדאטהפריים בהתאם לבחירות
filtered_df = df[
    (df["קטגוריה"].isin(cat_filter)) &
    (df["תאריך"] >= pd.to_datetime(date_range[0])) &
    (df["תאריך"] <= pd.to_datetime(date_range[1]))
]

# הצגת סטטיסטיקות עיקריות
st.subheader("מדדים עיקריים")
col1, col2, col3 = st.columns(3)
col1.metric("סך רשומות", len(filtered_df))
col2.metric("ערך ממוצע", f"{filtered_df['ערך'].mean():.2f}")
col3.metric("סכום כולל", f"{filtered_df['סכום'].sum()}")

# הצגת גרף
st.subheader("גרף ערך לאורך זמן")
st.line_chart(filtered_df.set_index("תאריך")["ערך"])

# הצגת טבלה
st.subheader("טבלת נתונים מסוננת")
st.dataframe(filtered_df, use_container_width=True)