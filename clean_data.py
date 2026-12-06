import pandas as pd
import matplotlib.pyplot as plt

# 1. FILE LOAD
try:
    df = pd.read_csv("bookings_messy.csv")
    print("File load hogayi!")
except FileNotFoundError:
    print("Error: file nahi mili!")
    exit()

print("BEFORE:", len(df), "rows")
print(df.head())
print(df.isnull().sum())

# 2. CLEANING
df = df.drop_duplicates()
df.columns = df.columns.str.strip().str.lower()

if 'area' in df.columns:
    df['area'] = df['area'].astype(str).str.strip().str.title()

for col in df.columns:
    if 'date' in col or 'booked' in col or 'scheduled' in col or '_at' in col:
        df[col] = pd.to_datetime(df[col], errors='coerce')

for col in df.columns:
    if 'price' in col or 'amount' in col or 'cost' in col:
        df[col] = df[col].astype(str).str.replace('Rs','', regex=False).str.replace(',','').str.strip()
        df[col] = pd.to_numeric(df[col], errors='coerce')
        df.loc[df[col] <= 0, col] = None

df = df.fillna({'area': 'Unknown'})
for col in df.columns:
    if df[col].dtype in ['int64','float64']:
        df[col] = df[col].fillna(df[col].median())

print("AFTER:", len(df), "rows")
print(df.isnull().sum())

# 3. EXPORT
df.to_csv("bookings_cleaned.csv", index=False)
print("bookings_cleaned.csv ban gayi!")

# 4. 3 CHARTS
if 'area' in df.columns:
    df['area'].value_counts().head(10).plot(kind='bar', title='Bookings by Area')
    plt.tight_layout(); plt.savefig("chart1_area.png"); plt.show()
    print("Insight 1: Sab se zyada bookings kis area se hain.")

price_col = [c for c in df.columns if 'price' in c or 'amount' in c or 'cost' in c]
if price_col:
    df[price_col[0]].hist(bins=20)
    plt.title('Price Distribution'); plt.xlabel('Price'); plt.ylabel('Count')
    plt.tight_layout(); plt.savefig("chart2_price.png"); plt.show()
    print("Insight 2: Zyada bookings kis price range me hain.")

date_col = [c for c in df.columns if 'date' in c or 'booked' in c or 'scheduled' in c or '_at' in c]
if date_col:
    df.groupby(df[date_col[0]].dt.to_period('M')).size().plot(kind='line', marker='o', title='Bookings Over Time')
    plt.tight_layout(); plt.savefig("chart3_time.png"); plt.show()
    print("Insight 3: Time ke saath bookings barh rahi hain ya kam.")

# 5. TEST CASES
print("--- TEST CASES ---")
print("Test 1 Normal - File load hui?", len(df) > 0)
print("Test 2 Invalid - Duplicates bache?", df.duplicated().sum() == 0)
print("Test 3 Edge - Negative price bacha?", (df[price_col[0]] < 0).sum() == 0 if price_col else "No price col")

# Outlier hatana - IQR method
price = price_col[0]
q1 = df[price].quantile(0.25)
q3 = df[price].quantile(0.75)
iqr = q3 - q1
df = df[(df[price] >= q1 - 1.5*iqr) & (df[price] <= q3 + 1.5*iqr)]
print("Outlier ke baad:", len(df))

# Final save
df.to_csv("bookings_cleaned.csv", index=False)
print("Clean file save ho gayi!")