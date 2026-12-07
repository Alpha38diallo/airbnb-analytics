# 🏠 Airbnb Analytics

A complete data analysis project exploring Airbnb listings in New York City.

This project demonstrates data cleaning, exploratory data analysis (EDA), and data visualization using Python, Pandas, Matplotlib, and Seaborn. The goal is to uncover trends in pricing, room types, host activity, availability, and customer reviews.

---

## 📌 Project Overview

The analysis focuses on Airbnb listings across New York City and aims to answer questions such as:

- Which neighbourhoods have the highest average prices?
- What are the most common room types?
- Who are the hosts with the most listings?
- How is listing availability distributed?
- Which neighbourhoods receive the most reviews?
- What relationships exist between numerical variables?

---

## 📂 Project Structure

```text
airbnb-analytics/
│
├── data/
│   ├── raw/
│   │   └── Airbnb_Open_Data.csv
│   │
│   └── processed/
│       └── airbnb_cleaned.csv
│
├── dashboard/
│   └── assets/
│       ├── 01_top_neighbourhoods_price.png
│       ├── 02_room_type_distribution.png
│       ├── 03_price_by_room_type.png
│       ├── 04_top_hosts_listings.png
│       ├── 05_price_distribution.png
│       ├── 06_availability_distribution.png
│       ├── 07_reviews_by_neighbourhood.png
│       └── 08_correlation_heatmap.png
│
├── src/
│   ├── transform.py
│   ├── analysis.py
│   └── visualization.py
│
├── requirements.txt
└── README.md
```

---

## 🛠 Technologies Used

- Python 3
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook (optional)
- Git & GitHub

---

## 📊 Data Cleaning

The original dataset contained:

- 102,599 rows
- 26 columns

Cleaning steps included:

- Removing duplicate records
- Handling missing values
- Converting price-related columns to numeric format
- Standardizing data types
- Removing unnecessary columns
- Validating availability values

Final cleaned dataset:

- 102,058 rows
- 24 columns

---

## 📈 Key Visualizations

### 1. Top 10 Most Expensive Neighbourhoods

![Top Neighbourhood Prices](dashboard/assets/01_top_neighbourhoods_price.png)

Identifies the neighbourhoods with the highest average Airbnb prices.

---

### 2. Room Type Distribution

![Room Type Distribution](dashboard/assets/02_room_type_distribution.png)

Shows the distribution of listings across room categories.

---

### 3. Average Price by Room Type

![Average Price by Room Type](dashboard/assets/03_price_by_room_type.png)

Compares average listing prices by room type.

---

### 4. Top 10 Hosts by Number of Listings

![Top Hosts](dashboard/assets/04_top_hosts_listings.png)

Highlights hosts with the largest number of properties.

---

### 5. Price Distribution

![Price Distribution](dashboard/assets/05_price_distribution.png)

Explores how listing prices are distributed throughout the dataset.

---

### 6. Availability Distribution

![Availability Distribution](dashboard/assets/06_availability_distribution.png)

Analyzes listing availability across the year.

---

### 7. Most Reviewed Neighbourhoods

![Most Reviewed Neighbourhoods](dashboard/assets/07_reviews_by_neighbourhood.png)

Shows areas generating the highest volume of customer reviews.

---

### 8. Correlation Heatmap

![Correlation Heatmap](dashboard/assets/08_correlation_heatmap.png)

Examines relationships between numerical variables.

---

## 🔍 Key Findings

### Pricing

- Several neighbourhoods exceed $1,000 average nightly prices.
- Price levels vary significantly between locations.

### Room Types

- Entire homes/apartments and private rooms dominate the platform.
- Shared rooms and hotel rooms represent a very small share of listings.

### Hosts

- A small number of professional hosts manage hundreds of listings.
- Blueground and Sonder (NYC) are among the largest operators in the dataset.

### Availability

- Many listings are available for very few days per year.
- Another large group remains available nearly year-round.

### Reviews

- Bedford-Stuyvesant, Williamsburg, and Harlem receive the highest volume of reviews.

### Correlations

- A perfect correlation was observed between price and service fee.
- Number of reviews and reviews per month show a moderate positive correlation.

---

## ⚠️ Dataset Notes

During the analysis, several characteristics of the dataset were identified:

- Price values appear unusually uniform compared to typical Airbnb market data.
- Service fee values are perfectly correlated with price.
- Results should therefore be interpreted as insights specific to this dataset.

---

## 🚀 How to Run

Clone the repository:

```bash
git clone https://github.com/Alpha38diallo/airbnb-analytics.git
```

Navigate to the project:

```bash
cd airbnb-analytics
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the data cleaning pipeline:

```bash
python src/transform.py
```

Run the analysis:

```bash
python src/analysis.py
```

Generate visualizations:

```bash
python src/visualization.py
```

---

## 📚 Data Source

Dataset obtained from Kaggle:

**Airbnb Open Data**

https://www.kaggle.com/datasets/arianazmoudeh/airbnbopendata

---

## 👨‍💻 Author

Alpha Diallo

- GitHub: https://github.com/Alpha38diallo

---

## ⭐ Project Purpose

This project was built to strengthen practical skills in:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Data Visualization
- Python Programming
- Portfolio Development for Data Analyst and Data Engineer roles