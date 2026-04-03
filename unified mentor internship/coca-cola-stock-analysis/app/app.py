import streamlit as st
import pandas as pd
import yfinance as yf
from sklearn.ensemble import RandomForestRegressor

st.set_page_config(page_title="Coca-Cola AI Dashboard", layout="wide")

st.markdown("""
    <style>
    .main {background-color: #0e1117;}
    .stMetric {text-align: center;}
    </style>
""", unsafe_allow_html=True)

st.title("📊 Coca-Cola Stock AI Dashboard")

ticker = "KO"

data = yf.download(ticker, start="2015-01-01")
data.reset_index(inplace=True)

data.columns = [col[0] if isinstance(col, tuple) else col for col in data.columns]

data['MA_20'] = data['Close'].rolling(20).mean()
data['MA_50'] = data['Close'].rolling(50).mean()
data['Daily_Return'] = data['Close'].pct_change()
data['Volatility'] = data['Daily_Return'].rolling(20).std()

data.dropna(inplace=True)

features = ['Open','High','Low','Volume',
            'MA_20','MA_50','Daily_Return','Volatility']

X = data[features]
y = data['Close']

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

st.sidebar.header("⚙️ Controls")

start_date = st.sidebar.date_input("Start Date", data['Date'].min())
end_date = st.sidebar.date_input("End Date", data['Date'].max())

filtered_data = data[(data['Date'] >= pd.to_datetime(start_date)) &
                     (data['Date'] <= pd.to_datetime(end_date))]

st.subheader("📈 Stock Price Trend")
st.line_chart(filtered_data[['Close','MA_20','MA_50']])

st.subheader("📡 Live Prediction")

live = yf.download(ticker, period="1d", interval="1m")
live.columns = [col[0] if isinstance(col, tuple) else col for col in live.columns]

live['MA_20'] = live['Close'].rolling(20).mean()
live['MA_50'] = live['Close'].rolling(50).mean()
live['Daily_Return'] = live['Close'].pct_change()
live['Volatility'] = live['Daily_Return'].rolling(20).std()

live.fillna(0, inplace=True)

latest = live[features].iloc[-1:]
pred = model.predict(latest)[0]
actual = live['Close'].iloc[-1]

col1, col2 = st.columns(2)

with col1:
    st.metric("📌 Predicted Price", f"${pred:.2f}")

with col2:
    st.metric("💰 Actual Price", f"${actual:.2f}")

st.subheader("📊 Model Insights")

st.write("Feature Importance:")
importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
}).sort_values(by="Importance", ascending=False)

st.bar_chart(importance.set_index("Feature"))