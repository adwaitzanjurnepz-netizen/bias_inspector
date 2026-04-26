import requests

url = "http://127.0.0.1:8000/api/analyze"
files = {'file': ('demo_dataset.csv', open('demo_dataset.csv', 'rb'))}
data = {
    'sensitive_attribute': 'Gender',
    'target_column': 'Loan_Approved_True',
    'prediction_column': 'Loan_Approved_Pred'
}

print("Testing Bias Inspector API...")
try:
    response = requests.post(url, files=files, data=data)
    response.raise_for_status()
    print("SUCCESS! Metrics calculated:")
    import json
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error testing backend: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print(e.response.text)
