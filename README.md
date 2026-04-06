# Chocolate-Data-Pipeline-Analysis
# 🍫 Chocolate Data Pipeline & Analysis

## 📌 Overview

This project builds an end-to-end **data pipeline** to collect, clean, analyze, and visualize chocolate product data using the OpenFoodFacts API.

The goal is to transform raw, messy API data into meaningful insights and visualizations.

---

## 🚀 Features

* 📡 Fetch real-world data from API
* 🧹 Clean and filter chocolate products
* 🗂 Convert JSON → structured CSV
* 📊 Perform basic data analysis
* 📈 Generate visualizations (PNG files)

---

## 🧱 Project Structure

```
Project_1/
│
├── data/
│   ├── raw JSON files
│   ├── chocolates.csv
│
├── output/
│   ├── top_brands.png
│   ├── type_distribution.png
│
├── fetch_data.py
├── data_pipeline.py
├── visualization.py
└── README.md
```

---

## ⚙️ Workflow

### 1. Data Collection

* Fetch data using OpenFoodFacts API
* Store raw data in JSON format

### 2. Data Cleaning

* Filter only chocolate-related products
* Remove invalid/missing records
* Normalize brand names
* Remove duplicates

### 3. Data Storage

* Convert cleaned data into CSV format

### 4. Data Analysis

* Count total products
* Identify top brands
* Analyze chocolate types (dark, milk, etc.)

### 5. Visualization

* Bar chart of top brands
* Distribution of chocolate types
* Save outputs as PNG images

---

## 📊 Sample Insights

* 🍫 **Dark chocolate dominates** the dataset
* 🏷 **Lindt is the most frequent brand**
* ⚠️ Raw data contains inconsistent brand naming
* 🌍 Categories are unstructured and require cleaning

---

## 🛠 Tech Stack

* Python
* Pandas
* Matplotlib
* Requests
* JSON / CSV handling

---

## ▶️ How to Run

### 1. Install dependencies

```
pip install pandas matplotlib requests
```

### 2. Run data fetching

```
python fetch_data.py
```

### 3. Run data pipeline

```
python data_pipeline.py
```

### 4. Run visualization

```
python visualization.py
```

---

## 📈 Output

Visualizations will be saved in:

```
output/
├── top_brands.png
├── type_distribution.png
```

---

## 🔮 Future Improvements

* Add more data (multiple API pages)
* Improve brand normalization
* Build recommendation system
* Add interactive dashboard

---

## 💡 Key Learning

This project demonstrates:

* Data pipeline building
* Data cleaning & transformation
* Real-world data challenges
* Basic data analysis & visualization

---

## 👨‍💻 Author

Prem
Engineering Student | Aspiring Data Engineer
