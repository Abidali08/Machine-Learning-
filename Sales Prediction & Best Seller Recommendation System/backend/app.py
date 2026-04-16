from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import joblib
import pandas as pd

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(BASE_DIR, '../model/model.pkl')
COLUMNS_PATH = os.path.join(BASE_DIR, '../model/columns.pkl')

model = joblib.load(MODEL_PATH)
columns = joblib.load(COLUMNS_PATH)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    data['Quantity'] = float(data['Quantity'])
    data['Discount'] = float(data['Discount'])
    import pandas as pd
    df = pd.DataFrame([data])
    df = pd.get_dummies(df)

    df = df.reindex(columns=columns, fill_value=0)

    prediction = model.predict(df)[0]

    return jsonify({'predicted_sales': prediction})

@app.route('/chart-data', methods=['GET'])
def chart_data():
    df = pd.read_csv('../data/sales.csv')

    # CATEGORY SALES
    category_sales = df.groupby('Category')['Sales'].sum().reset_index()

    # SUB-CATEGORY SALES
    subcategory_sales = df.groupby('Sub-Category')['Sales'].sum().reset_index()

    return jsonify({
        "categories": category_sales.to_dict(orient="records"),
        "subcategories": subcategory_sales.to_dict(orient="records")
    })

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0', port=3000)