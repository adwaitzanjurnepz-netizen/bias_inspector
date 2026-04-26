import os
import json
from google import genai
from google.genai import types

def get_client():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        return None
    return genai.Client(api_key=api_key)

def infer_dataset_schema(csv_headers, sample_data):
    client = get_client()
    if not client:
        return {"sensitive_attribute": "", "target_column": "", "prediction_column": ""}
        
    prompt = f"""
    Analyze the following dataset to identify column schemas.
    Headers: {csv_headers}
    Sample Data: {sample_data}
    
    Determine the most likely:
    1. 'sensitive_attribute' (demographic feature for fairness testing, e.g., Race, Gender).
    2. 'target_column' (the ground truth outcome, e.g., Loan_Approved_True).
    3. 'prediction_column' (the model's predicted outcome, e.g., Loan_Approved_Pred).

    Respond with ONLY a raw JSON dictionary without markdown formatting.
    Example: {{"sensitive_attribute": "Age", "target_column": "approved", "prediction_column": "model_output"}}
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        text = response.text.replace('```json', '').replace('```', '').strip()
        return json.loads(text)
    except Exception:
        return {"sensitive_attribute": "", "target_column": "", "prediction_column": ""}

def generate_bias_mitigation_suggestions(metrics_by_group, sensitive_attribute):
    client = get_client()
    if not client:
        # Fallback to rule-based insights if no API key is set
        suggestions = []
        for group, metrics in metrics_by_group.items():
            if metrics['disparate_impact'] < 0.8:
                suggestions.append(f"Group '{group}' has a Disparate Impact ratio of {metrics['disparate_impact']:.2f} (< 0.8).")
            if metrics['equal_opportunity_diff'] < -0.1:
                suggestions.append(f"Group '{group}' has an Equal Opportunity Difference of {metrics['equal_opportunity_diff']:.2f}.")
        if not suggestions:
            suggestions.append(f"No significant bias detected across the '{sensitive_attribute}'.")
        return suggestions
        
    metrics_str = json.dumps(metrics_by_group, indent=2)
    prompt = f"""
    You are an expert AI Fairness Auditor.
    I have evaluated an AI model across the sensitive attribute '{sensitive_attribute}'.
    Here are the mathematical fairness metrics grouped by demographic:
    {metrics_str}
    
    Disparate impact < 0.8 is biased. Equal Opportunity Difference < -0.1 is biased.
    Please draw 3 brief, concrete conclusions about the fairness of this model. Also suggest specific mitigations (e.g., re-weighting, threshold adjustment).
    Do not use markdown headers, just return a list of 3 bullet points starting with exactly '• '.
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        points = [p.strip() for p in response.text.split('•') if p.strip()]
        return points
    except Exception as e:
        return [f"Error connecting to Gemini: {str(e)}"]
