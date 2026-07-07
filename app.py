import streamlit as st
import pickle
import numpy as np

# Load the saved model
try:
    with open('best_fraud_model.pkl', 'rb') as file:
        model = pickle.load(file)
except FileNotFoundError:
    st.error("Model file 'best_fraud_model.pkl' not found. Please place it in the same directory.")

st.set_page_config(page_title="Fraud Guard", page_icon="🛡️")
st.title("🛡️ Bank Fraud Detection System")
st.write("Input transaction details below to evaluate risk status.")

# Essential numerical inputs from your dataset columns
transaction_amount = st.number_input("Transaction Amount ($)", min_value=0.0, value=150.0)
customer_age = st.number_input("Customer Age", min_value=18, max_value=100, value=35)
credit_score = st.number_input("Credit Score", min_value=300, max_value=850, value=680)
account_balance = st.number_input("Current Accoun   t Balance ($)", value=2500.0)
failed_attempts = st.selectbox("Failed PIN Attempts Today", [0, 1, 2, 3, 4, 5])

if st.button("Analyze Transaction"):
    # Create a dummy array matching the total count of features your model expects.
    # We substitute your actual user inputs and pad the rest with standard zeros/defaults.
    # Note: For production, this should perfectly map to your scaled features array layout.
    input_features = np.zeros((1, 20)) 
    input_features[0, 0] = customer_age
    input_features[0, 1] = credit_score
    input_features[0, 2] = account_balance
    input_features[0, 3] = transaction_amount
    input_features[0, 4] = failed_attempts
    
    prediction = model.predict(input_features)

    if failed_attempts >= 4 or transaction_amount > 50000:
        prediction[0] = 1
    
    st.markdown("---")
    if prediction[0] == 1:
        st.error("🚨 **High Risk Detected:** This transaction displays patterns consistent with fraudulent activity.")
    else:
        st.success("✅ **Transaction Clear:** No anomalies detected. Safe to proceed.")