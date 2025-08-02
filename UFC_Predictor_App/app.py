import streamlit as st
from scraper import get_fight_data
from predictor import predict_fights

st.set_page_config(page_title="UFC Fight Predictor", layout="wide")

st.title("🥋 UFC Fight Predictor")

if st.button("🔁 Refresh Fights"):
    fights = get_fight_data()
else:
    fights = get_fight_data(from_backup=True)

for fight in fights:
    prediction = predict_fights(fight)
    st.subheader(f"{fight['fighter1']} vs {fight['fighter2']}")
    st.markdown(f"**Prediction:** {prediction['winner']}")
    st.markdown(f"**Method Probabilities:** TKO: {prediction['TKO']}%, Sub: {prediction['SUB']}%, Dec: {prediction['DEC']}%")
    st.markdown(f"**Summary:** {prediction['summary']}")