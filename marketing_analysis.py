import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('/Users/codelearner/dibimbing/Mini Project 4/marketing_campaign_dataset.csv')
print(df.head())

# Mengubah kolom Date menjadi datetime
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Menampilkan informasi dasar tentang dataset
print(df.info())

# Melihat statistik deskriptif untuk kolom numerik
print(df.describe())

# Memeriksa missing values
print(df.isnull().sum())

# Memeriksa apakah ada duplikat di seluruh DataFrame
duplicated_rows = df[df.duplicated()]

# Menampilkan jumlah duplikat yang terdeteksi
print(f"Jumlah duplikat yang ditemukan: {duplicated_rows.shape[0]}")

# Menampilkan beberapa baris duplikat
print(duplicated_rows.head())


# Feature Engineering 1
# Ekstraksi fitur waktu dari kolom Date

# 1. Tahun
df['Year'] = df['Date'].dt.year

# 2. Bulan dalam angka (1–12)
df['Month'] = df['Date'].dt.month

# 3. Kuartal (1–4)
df['Quarter'] = df['Date'].dt.quarter

# 4. Hari dalam bentuk nama (Monday, Tuesday, ...)
df['Weekday'] = df['Date'].dt.day_name()

# 5. Apakah hari ini weekend? (Saturday/Sunday → 1)
df['Is_Weekend'] = df['Weekday'].isin(['Saturday', 'Sunday']).astype(int)

# Menampilkan 5 baris teratas untuk mengecek hasil
print(df[['Date', 'Year', 'Month', 'Quarter', 'Weekday', 'Is_Weekend']].head())

# Feature Engineering 2
# Menghitung metrik penting untuk analisis campaign

# 1. CTR (Click Through Rate)
df['CTR'] = df['Clicks'] / df['Impressions']

# 2. CPC (Cost per Click)
df['CPC'] = df['Acquisition_Cost'] / df['Clicks']

# 3. CPM (Cost per 1000 Impressions)
df['CPM'] = df['Acquisition_Cost'] / (df['Impressions'] / 1000)

# 4. CPA (Cost per Acquisition)
# Conversion_Rate * Impressions = estimated conversions
df['Estimated_Conversions'] = df['Conversion_Rate'] * df['Impressions']
df['CPA'] = df['Acquisition_Cost'] / df['Estimated_Conversions']

# 5. Revenue (ROI * Acquisition Cost)
df['Revenue'] = df['ROI'] * df['Acquisition_Cost']

# 6. Profit
df['Profit'] = df['Revenue'] - df['Acquisition_Cost']

# Menampilkan sample hasil feature engineering step 2
print(df[['CTR', 'CPC', 'CPM', 'Estimated_Conversions', 'CPA', 'Revenue', 'Profit']].head())



# Export Dataset Final untuk Tableau

# Menyimpan dataset yang sudah bersih dan lengkap fitur
output_path_csv = '/Users/codelearner/dibimbing/Mini Project 4/marketing_campaign_final.csv'
df.to_csv(output_path_csv, index=False)

# (Opsional) Simpan juga ke Excel
output_path_excel = '/Users/codelearner/dibimbing/Mini Project 4/marketing_campaign_final.xlsx'
df.to_excel(output_path_excel, index=False)

# Konfirmasi hasil
print("Export selesai!")
print(f"File CSV disimpan di: {output_path_csv}")
print(f"File Excel disimpan di: {output_path_excel}")
print(f"Jumlah baris: {df.shape[0]}, Jumlah kolom: {df.shape[1]}")