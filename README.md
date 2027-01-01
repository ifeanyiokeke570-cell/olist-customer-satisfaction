# Olist Customer Satisfaction Prediction

This project predicts whether a customer is likely to be satisfied with a delivered order, using data from Olist, a Brazilian e-commerce platform.

**Live app:** https://olist-customer-satisfaction-sn6ecnagqhgxe688kmsx6z.streamlit.app/

## What it predicts

| Result | Review score |
|---|---|
| Satisfied | 4 or 5 stars |
| Not satisfied | 1 to 3 stars |

## Inputs

- Item price, freight cost, total paid, installments and payment type
- Product category and weight
- Delivery time and days early or late
- Seller state and customer state

## Model

A random forest classifier. Numeric features are imputed and scaled, and categorical features are one-hot encoded.

## Files

- `app.py`: the Streamlit app
- `preprocessor.pkl`: prepares the input data
- `olist_satisfaction_rf_model.pkl`: the trained model (compressed)
- `scripts/`: notebooks for analysis and modelling
- `requirements.txt`: Python packages needed

## Dataset

The data is not included in this repository. Download the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle.

## Run it locally

```bash
git clone https://github.com/ifeanyiokeke570-cell/olist-customer-satisfaction.git
cd olist-customer-satisfaction
pip install -r requirements.txt
streamlit run app.py
```
