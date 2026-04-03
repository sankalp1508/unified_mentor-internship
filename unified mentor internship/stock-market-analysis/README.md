# 📈 Stock Market Analysis & Prediction Web App

🚀 This project is a complete end-to-end Data Science application that analyzes stock market data and predicts the closing price using Machine Learning. The final model is deployed using Django as a web application.

---

## 🔥 Features

* 📊 Exploratory Data Analysis (EDA) using Pandas & Seaborn
* 📉 Correlation analysis and data visualization
* ⚙️ Feature Engineering (Moving Average & Volatility)
* 🧠 Machine Learning Model (Random Forest Regressor)
* 🌐 Django Web Application for real-time predictions
* 📥 User input → 📤 Instant stock price prediction

---

## 🛠️ Tech Stack

* Python 🐍
* Pandas, NumPy
* Matplotlib, Seaborn
* Scikit-learn
* Django
* HTML/CSS

---

## 📁 Project Structure

```
stock-market-analysis/
│
├── data/
│   └── stocks.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model.py
│   └── utils.py
│
├── stock_project/
│   ├── manage.py
│   ├── predictor/
│   │   ├── templates/
│   │   │   └── index.html
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── model.pkl
│   │
│   └── stock_project/
│       ├── settings.py
│       ├── urls.py
│
└── README.md
```

---

## ⚙️ How to Run the Project

### 1️⃣ Clone the Repository

```
git clone https://github.com/your-username/stock-market-analysis.git
cd stock-market-analysis
```

---

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Run Django Server

```
cd stock_project
python manage.py runserver
```

---

### 4️⃣ Open in Browser

```
http://127.0.0.1:8000/
```

---

## 📊 Machine Learning Model

* Model Used: Random Forest Regressor
* Input Features:

  * Open
  * High
  * Low
  * Volume
* Target:

  * Closing Price

---

## 📌 Key Insights

* Strong correlation exists between Open, High, Low, and Close prices
* Vo
