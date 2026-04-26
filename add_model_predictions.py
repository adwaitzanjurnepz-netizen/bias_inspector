import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import sys

def main(input_csv, target_column):
    print(f"Loading {input_csv}...")
    try:
        df = pd.read_csv(input_csv)
    except Exception as e:
        print(f"Could not read CSV: {e}")
        return

    if target_column not in df.columns:
        print(f"Target column '{target_column}' not found in {input_csv}")
        return

    # Drop NaNs for simplicity
    df = df.dropna()

    # Simple feature encoding for training a dummy model
    X = df.drop(columns=[target_column])
    y = df[target_column]
    
    # Encode categorical columns
    for col in X.select_dtypes(include=['object']).columns:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))

    # Also encode target if it's text
    y_encoded = y
    if y.dtype == 'object':
        le_y = LabelEncoder()
        y_encoded = le_y.fit_transform(y)

    print("Training a quick Random Forest model to generate 'Predictions'...")
    model = RandomForestClassifier(n_estimators=20, random_state=42)
    # We train and predict on the whole dataset strictly to generate fake "Model Predictions" for testing our Bias Inspector
    model.fit(X, y_encoded)
    preds = model.predict(X)

    # If target was encoded, decode predictions back to text for readability
    if y.dtype == 'object':
        preds = le_y.inverse_transform(preds)

    df['Model_Prediction'] = preds
    
    output_name = input_csv.replace('.csv', '_with_predictions.csv')
    df.to_csv(output_name, index=False)
    print(f"Success! Saved new dataset to: {output_name}")
    print("Upload this file to Bias Inspector! Use your chosen sensitive attribute, target, and 'Model_Prediction' as the prediction column.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python add_model_predictions.py <dataset.csv> <target_column_name>")
    else:
        main(sys.argv[1], sys.argv[2])
