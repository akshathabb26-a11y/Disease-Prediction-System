import streamlit as st
import pandas as pd
import base64
from model import predict_disease


def set_background(image_file):

    with open(image_file, "rb") as f:
        data = f.read()

    encoded = base64.b64encode(data).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
        background-image:url("data:image/png;base64,{encoded}");
        background-size:cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )


set_background("background.jpg")

st.image("logo.png", width=80)

st.title("AI Disease Prediction System")

name = st.text_input("Patient Name")
age = st.number_input("Age",0,100)
gender = st.selectbox("Gender",["Male","Female","Other"])


data = pd.read_csv("disease_symptom_dataset.csv")
info = pd.read_csv("disease_information.csv")

symptoms = list(data.columns[:-1])

st.subheader("Select Symptoms")

selected = st.multiselect("Choose Symptoms", symptoms)

symptom_vector = []

for s in symptoms:

    if s in selected:
        symptom_vector.append(1)
    else:
        symptom_vector.append(0)


if st.button("Predict Disease"):

    disease, confidence = predict_disease(symptom_vector)

    st.success(f"Predicted Disease: {disease}")
    st.info(f"Confidence Score: {confidence:.2f}%")

    details = info[info["disease"]==disease]

    if not details.empty:

        st.subheader("Description")
        st.write(details.iloc[0]["description"])

        st.subheader("Precautions")
        st.write(details.iloc[0]["precautions"])

        st.subheader("Medicines")
        st.write(details.iloc[0]["medicine"])

        st.subheader("Home Remedies")
        st.write(details.iloc[0]["remedies"])

       
        st.subheader("Find Nearby Clinics")

city = st.text_input("Enter your City to see nearby clinics")

if city:

    map_query = f"clinics near {city}"

    map_url = f"https://www.google.com/maps?q={map_query}&output=embed"

    st.markdown(
        f'<iframe width="700" height="500" src="{map_url}"></iframe>',
        unsafe_allow_html=True
    )
    

    