# Olist Customer Satisfaction Predictor

A Streamlit web app that predicts whether a customer is likely to be satisfied with a delivered order, using a Random Forest classifier trained on Olist e-commerce data from Brazil.

**Live app:** https://olist-customer-satisfaction-sn6ecnagqhgxe688kmsx6z.streamlit.app/

**Note:** This project is for learning and demonstration. Predictions are estimates and can be wrong.

## Features

- Simple web form for entering order details
- Random Forest model with a saved preprocessor
- Predicts satisfied or not satisfied, with the model's score
- Runs online or on your own computer

## Tech Stack

- Python 3.13
- Streamlit
- scikit-learn 1.10.0
- pandas, NumPy, joblib

## Project Structure

```
olist-customer-satisfaction/
├── app.py                            # Streamlit application
├── preprocessor.pkl                  # Saved data preparation steps
├── olist_satisfaction_rf_model.pkl   # Trained model (compressed)
├── requirements.txt                  # Python dependencies
├── README.md                         # Project documentation
└── scripts/                          # Analysis and modelling notebooks
```

## Getting Started

You need Python 3.13 and Git.

```bash
git clone https://github.com/ifeanyiokeke570-cell/olist-customer-satisfaction.git
cd olist-customer-satisfaction
python -m venv data-project
source data-project/Scripts/activate
pip install -r requirements.txt
```

These commands are for Git Bash on Windows. On macOS or Linux, use `python3 -m venv data-project` and `source data-project/bin/activate`.

## Run the App

```bash
streamlit run app.py
```

The app opens in your browser. Press `Ctrl+C` in the terminal to stop it.

## Input Features

| Feature | Type | Description |
|---|---|---|
| price | Numeric | Item price (R$) |
| freight_value | Numeric | Freight cost (R$) |
| delivery_days | Numeric | Days from purchase to delivery |
| delay_days | Numeric | Days late (negative means early) |
| product_weight_g | Numeric | Product weight in grams |
| payment_installments | Numeric | Number of installments |
| payment_value | Numeric | Total paid (R$) |
| product_category_name_english | Categorical | Product category |
| seller_state | Categorical | Seller's state |
| customer_state | Categorical | Customer's state |
| payment_type | Categorical | Payment method |

## How It Works

1. The app loads the model and preprocessor once and caches them.
2. Your inputs are placed in a single row.
3. The preprocessor fills any missing values, scales the numbers and one-hot encodes the categories.
4. The model predicts the result.

| Prediction | Meaning | Review score |
|---|---|---|
| 1 | Satisfied | 4 or 5 stars |
| 0 | Not satisfied | 1 to 3 stars |

## Results

Tested on 23,123 orders, the Random Forest reached **83% accuracy**. Always guessing "satisfied" would score about 75% on the same data.

| Class | Precision | Recall | F1-score |
|---|---|---|---|
| Not satisfied (1 to 3 stars) | 0.72 | 0.52 | 0.60 |
| Satisfied (4 or 5 stars) | 0.85 | 0.93 | 0.89 |

Note: rows from the same order may appear in both training and test data, so these scores may be optimistic.

## Dataset

[Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle. The data is not included in this repository.

## Troubleshooting

- **`streamlit: command not found`:** activate the environment, or run `python -m streamlit run app.py`.
- **Error while loading the model:** install the scikit-learn version listed in `requirements.txt`.

## Author

Ifeanyi Okeke
