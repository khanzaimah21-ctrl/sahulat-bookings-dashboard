import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sahulat Bookings Dashboard", layout="wide")
st.title("📊 Sahulat - Bookings Dashboard")
st.write("Cleaned & Verified Data | Outliers Removed")

df = pd.read_csv("bookings_cleaned.csv")
price_col = [c for c in df.columns if 'price' in c or 'amount' in c][0]

# Outlier dobara check - professional safety
q1 = df[price_col].quantile(0.25)
q3 = df[price_col].quantile(0.75)
iqr = q3 - q1
df = df[(df[price_col] >= q1 - 1.5*iqr) & (df[price_col] <= q3 + 1.5*iqr)]
df = df.drop_duplicates()

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Bookings", len(df))
c2.metric("Total Areas", df['area'].nunique())
c3.metric("Avg Price (PKR)", round(df[price_col].mean(), 0))
c4.metric("Median Price (PKR)", round(df[price_col].median(), 0))

areas = st.multiselect("Area Filter:", df['area'].unique(), default=df['area'].unique())
df2 = df[df['area'].isin(areas)]

st.subheader("Cleaned Data Preview")
st.dataframe(df2.head(15), use_container_width=True)

st.subheader("1. Bookings by Area")
fig1, ax1 = plt.subplots(figsize=(10,4))
df2['area'].value_counts().head(10).plot(kind='bar', ax=ax1, color='#2E86C1')
ax1.set_ylabel("Bookings")
plt.xticks(rotation=30)
st.pyplot(fig1)

st.subheader("2. Price Distribution (Outliers Removed)")
fig2, ax2 = plt.subplots(figsize=(10,4))
df2[price_col].hist(ax=ax2, bins=25, color='#27AE60', edgecolor='white')
ax2.set_xlabel("Price (PKR)")
ax2.set_ylabel("Count")
st.pyplot(fig2)

st.subheader("3. Bookings Trend Over Time")
df2['booked_at'] = pd.to_datetime(df2['booked_at'], errors='coerce')
trend = df2.groupby(df2['booked_at'].dt.to_period('M')).size()
fig3, ax3 = plt.subplots(figsize=(10,4))
trend.plot(ax=ax3, marker='o', color='#E67E22', linewidth=2)
ax3.set_ylabel("Bookings")
plt.xticks(rotation=30)
st.pyplot(fig3)

st.success(f"Insights: {df2['area'].value_counts().index[0]} me sab se zyada bookings. Median price {round(df2[price_col].median(),0)} PKR hai, jo average se zyada reliable hai.")