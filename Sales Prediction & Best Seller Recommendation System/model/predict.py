import pandas as pd
import joblib

# Load model + training columns
model = joblib.load('model.pkl')
columns = joblib.load('columns.pkl')


def predict(data_dict):
    # -----------------------------
    # 1. Convert input safely
    # -----------------------------
    data_dict['Quantity'] = float(data_dict.get('Quantity', 0))
    data_dict['Discount'] = float(data_dict.get('Discount', 0))

    # -----------------------------
    # 2. Convert to DataFrame
    # -----------------------------
    df = pd.DataFrame([data_dict])

    # -----------------------------
    # 3. One-hot encoding
    # -----------------------------
    df = pd.get_dummies(df)

    # -----------------------------
    # 4. Align columns (VERY IMPORTANT)
    # -----------------------------
    df = df.reindex(columns=columns, fill_value=0)

    # -----------------------------
    # 5. Predict (force single value)
    # -----------------------------
    prediction = model.predict(df)[0]

    # -----------------------------
    # 6. Return clean output
    # -----------------------------
    return float(prediction)