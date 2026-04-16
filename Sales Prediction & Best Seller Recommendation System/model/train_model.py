import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

# Load data
df = pd.read_csv('../data/sales.csv')

# ----------------------------
# FEATURE ENGINEERING
# ----------------------------
df = df[['Category', 'Sub-Category', 'Quantity', 'Discount', 'Sales']]

df['Discount_Impact'] = df['Quantity'] * df['Discount']

# ----------------------------
# ENCODING
# ----------------------------
df = pd.get_dummies(df, columns=['Category', 'Sub-Category'])

# ----------------------------
# FEATURES & TARGET
# ----------------------------
X = df.drop('Sales', axis=1)
y = df['Sales']

# Save columns for inference
joblib.dump(X.columns, 'columns.pkl')

# ----------------------------
# TRAIN TEST SPLIT
# ----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ----------------------------
# MODEL
# ----------------------------
model = RandomForestRegressor(
    n_estimators=300,
    max_depth=20,
    random_state=42
)

# IMPORTANT: TRAIN MODEL
model.fit(X_train, y_train)

# ----------------------------
# SAVE MODEL
# ----------------------------
joblib.dump(model, 'model.pkl')

# Optional: accuracy check
score = model.score(X_test, y_test)
print("✅ Model R² Score:", score)
print("✅ Model trained and saved!")