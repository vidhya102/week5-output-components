import streamlit as st

st.title("Week 5 - Output Components Demo")

st.write("This page shows how we can display model output using Streamlit.")

# Fake prediction output
prediction = "Dog"
confidence = 0.87

st.subheader("Prediction Result")
st.success(f"Predicted Class: {prediction}")

st.subheader("Confidence Score")
st.write(f"Confidence: {confidence*100:.2f}%")

st.info("Next week we will connect this to your real model.")
