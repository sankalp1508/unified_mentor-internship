import streamlit as st
import pandas as pd
from src.modeling import predict_life_expectancy

st.set_page_config(page_title="Life Expectancy Predictor", layout="wide")

st.title("🌍 Life Expectancy Prediction Dashboard")

df = pd.read_csv("data/Life Expectancy Data.csv")
countries = sorted(df["Country"].unique())

col_a, col_b, col_c = st.columns([1, 2, 1])

with col_b:
    Country = st.selectbox("Select Country", countries)
    Year = st.slider("Year", 2000, 2015, 2010)
    Status = st.selectbox("Status", ["Developing", "Developed"])

status_mapping = {"Developing": 0, "Developed": 1}
Status_encoded = status_mapping[Status]
country_encoder = {country: idx for idx, country in enumerate(countries)}
Country_encoded = country_encoder[Country]

st.divider()

st.header("🩺 Health Indicators")

col1, col2 = st.columns(2)

with col1:
    Adult_Mortality = st.slider("Adult Mortality (per 1000)", 0.0, 500.0, 150.0)
    infant_deaths = st.slider("Infant Deaths", 0, 1000, 50)
    HIV_AIDS = st.slider("HIV/AIDS (per 1000)", 0.0, 20.0, 0.5)
    Measles = st.slider("Measles Cases", 0, 10000, 100)
    BMI = st.slider("BMI", 10.0, 40.0, 22.0)

with col2:
    Hepatitis_B = st.slider("Hepatitis B Immunization (%)", 0, 100, 75)
    Polio = st.slider("Polio Immunization (%)", 0, 100, 80)
    Diphtheria = st.slider("Diphtheria Immunization (%)", 0, 100, 75)
    under_five_deaths = st.slider("Under-Five Deaths", 0, 1000, 60)
    thinness_1_19 = st.slider("Thinness 1-19 Years (%)", 0.0, 30.0, 5.0)

st.divider()

st.header("💰 Socioeconomic Indicators")

col3, col4 = st.columns(2)

with col3:
    GDP = st.slider("GDP (USD)", 0.0, 100000.0, 10000.0)
    Population = st.slider("Population", 1000, 200000000, 1000000)
    Schooling = st.slider("Schooling (Years)", 0.0, 20.0, 10.0)

with col4:
    Alcohol = st.slider("Alcohol (Liters per capita)", 0.0, 20.0, 2.0)
    Total_expenditure = st.slider("Total Health Expenditure (%)", 0.0, 20.0, 5.0)
    Income_composition = st.slider("Income Composition Index (0-1)", 0.0, 1.0, 0.5)
    thinness_5_9 = st.slider("Thinness 5-9 Years (%)", 0.0, 30.0, 5.0)
    percentage_expenditure = st.slider("Health Expenditure (% of GDP)", 0.0, 20.0, 5.0)

st.divider()

col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])

with col_btn2:
    predict = st.button("Predict Life Expectancy")

if predict:
    input_data = {
        "Country": Country_encoded,
        "Year": Year,
        "Status": Status_encoded,
        "Adult Mortality": Adult_Mortality,
        "infant deaths": infant_deaths,
        "Alcohol": Alcohol,
        "percentage expenditure": percentage_expenditure,
        "Hepatitis B": Hepatitis_B,
        "Measles": Measles,
        "BMI": BMI,
        "under-five deaths": under_five_deaths,
        "Polio": Polio,
        "Total expenditure": Total_expenditure,
        "Diphtheria": Diphtheria,
        "HIV/AIDS": HIV_AIDS,
        "GDP": GDP,
        "Population": Population,
        "thinness  1-19 years": thinness_1_19,
        "thinness 5-9 years": thinness_5_9,
        "Income composition of resources": Income_composition,
        "Schooling": Schooling
    }

    prediction = predict_life_expectancy(input_data)

    st.divider()
    st.metric("Predicted Life Expectancy", f"{prediction:.2f} Years")
    st.progress(int(prediction))

    if prediction < 55:
        st.error("Low Life Expectancy Country")
    elif prediction < 70:
        st.warning("Medium Life Expectancy Country")
    else:
        st.success("High Life Expectancy Country")