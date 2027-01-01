import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Olist customer satisfaction")


@st.cache_resource
def load_files():
    model = joblib.load("olist_satisfaction_rf_model.pkl")
    preprocessor = joblib.load("preprocessor.pkl")
    return model, preprocessor


model, preprocessor = load_files()

# Read the column names and category choices saved during training
num_cols = list(preprocessor.transformers_[0][2])
cat_cols = list(preprocessor.transformers_[1][2])
encoder = preprocessor.named_transformers_["cat"].named_steps["encoder"]
choices = dict(zip(cat_cols, encoder.categories_))

st.title("Will the customer be satisfied?")
st.write("Enter the details of a delivered order.")

with st.form("order"):
    price = st.number_input("Item price (R$)", min_value=0.0, value=100.0)
    freight = st.number_input("Freight cost (R$)", min_value=0.0, value=20.0)
    payment_value = st.number_input("Total paid (R$)", min_value=0.0, value=120.0)
    installments = st.number_input("Payment installments", min_value=0, value=1)
    weight = st.number_input("Product weight (g)", min_value=0, value=500)
    delivery_days = st.number_input("Days from purchase to delivery", min_value=0, value=10)
    delay_days = st.number_input(
        "Days late (use a negative number if it arrived early)", value=-5
    )
    category = st.selectbox("Product category", choices["product_category_name_english"])
    seller_state = st.selectbox("Seller state", choices["seller_state"])
    customer_state = st.selectbox("Customer state", choices["customer_state"])
    payment_type = st.selectbox("Payment type", choices["payment_type"])
    submitted = st.form_submit_button("Predict")

if submitted:
    values = {
        "price": price,
        "freight_value": freight,
        "delivery_days": delivery_days,
        "delay_days": delay_days,
        "product_weight_g": weight,
        "payment_installments": installments,
        "payment_value": payment_value,
        "product_category_name_english": category,
        "seller_state": seller_state,
        "customer_state": customer_state,
        "payment_type": payment_type,
    }
    order = pd.DataFrame([values])[num_cols + cat_cols]

    # Prepare the input the same way as the training data
    processed = preprocessor.transform(order)
    if hasattr(processed, "toarray"):
        processed = processed.toarray()
    processed = pd.DataFrame(processed, columns=preprocessor.get_feature_names_out())

    prediction = model.predict(processed)[0]
    chance = model.predict_proba(processed)[0][list(model.classes_).index(1)]

    if prediction == 1:
        st.success("Likely satisfied (4 or 5 stars)")
    else:
        st.error("Likely not satisfied (1 to 3 stars)")
    st.write(f"Model's score for satisfied: {chance:.0%}")