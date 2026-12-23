import streamlit as st
import joblib
import numpy as np

model = joblib.load('model.joblib')

st.title("Titanic Survival Prediction 🚢")
st.write("Enter passenger details to predict survival")

pclass = st.selectbox("Passenger Class", [1, 2, 3])
sex = st.selectbox("Sex", ["Female", "Male"])
age = st.slider("Age", 0, 100, 25)
fare = st.slider("Fare", 0, 500, 50)

sex_val = 1 if sex == "Female" else 0

if st.button("Predict"):
    data = np.array([[pclass, sex_val, age, fare]])
    pred = model.predict(data)[0]
    if pred == 1:
        st.success("Survived! 🎉")
    else:
        st.error("Did Not Survive 😢")
