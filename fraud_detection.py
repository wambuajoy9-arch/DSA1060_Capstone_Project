import streamlit as st
import pandas as pd
import joblib

@st.cache_resource
def load_model():
    return joblib.load("fraud_detection_model.pkl")

model = load_model()

st.title("Fraud Detection App")
st.markdown("Enter the transaction details to check whether it looks fraudulent.")
st.divider()

transaction_type = st.selectbox(
    "Transaction Type", ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
)
amount = st.number_input("Amount", min_value=0.0, value=5000.0)
oldbalanceOrg = st.number_input("Old Balance of Origin Account", min_value=0.0, value=5000.0)
newbalanceOrig = st.number_input("New Balance of Origin Account", min_value=0.0, value=0.0)
oldbalanceDest = st.number_input("Old Balance of Destination Account", min_value=0.0, value=0.0)
newbalanceDest = st.number_input("New Balance of Destination Account", min_value=0.0, value=0.0)

threshold = st.slider("Fraud alert threshold", 0.05, 0.95, 0.50, 0.05)

if st.button("Predict"):
    input_data = pd.DataFrame({
        "type": [transaction_type],
        "amount": [amount],
        "oldbalanceOrg": [oldbalanceOrg],
        "newbalanceOrig": [newbalanceOrig],
        "oldbalanceDest": [oldbalanceDest],
        "newbalanceDest": [newbalanceDest],
    })

    try:
        proba = model.predict_proba(input_data)[0][1]
    except Exception as e:
        st.error(f"Model input mismatch: {e}")
        st.stop()

    st.subheader("Prediction Result")
    st.metric("Fraud probability", f"{proba:.1%}")

    if proba >= threshold:
        st.error("This transaction is flagged as FRAUDULENT.")
    else:
        st.success("This transaction looks LEGITIMATE.")
