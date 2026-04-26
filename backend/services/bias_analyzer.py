import pandas as pd
from sklearn.metrics import confusion_matrix

def calculate_group_metrics(y_true, y_pred):
    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])
    if cm.shape == (2,2):
        tn, fp, fn, tp = cm.ravel()
    elif cm.shape == (1,1):
        target_val = int(y_true.iloc[0])
        pred_val = int(y_pred.iloc[0])
        tp = int(target_val == 1 and pred_val == 1) * len(y_true)
        tn = int(target_val == 0 and pred_val == 0) * len(y_true)
        fp = int(target_val == 0 and pred_val == 1) * len(y_true)
        fn = int(target_val == 1 and pred_val == 0) * len(y_true)
    else:
        tn, fp, fn, tp = 0,0,0,0

    eps = 1e-7
    tpr = tp / (tp + fn + eps)
    fpr = fp / (fp + tn + eps)
    fnr = fn / (tp + fn + eps)
    tnr = tn / (fp + tn + eps)
    selection_rate = (tp + fp) / (tp + fp + tn + fn + eps)
    
    return {
        "total": len(y_true),
        "tp": int(tp), "tn": int(tn), "fp": int(fp), "fn": int(fn),
        "tpr": float(tpr), "fpr": float(fpr), "fnr": float(fnr), "tnr": float(tnr),
        "selection_rate": float(selection_rate)
    }

def analyze_bias(df: pd.DataFrame, target_col: str, pred_col: str, sensitive_col: str):
    groups = df[sensitive_col].unique()
    metrics_by_group = {}
    
    for group in groups:
        group_df = df[df[sensitive_col] == group]
        y_true = group_df[target_col]
        y_pred = group_df[pred_col]
        metrics = calculate_group_metrics(y_true, y_pred)
        metrics_by_group[str(group)] = metrics
        
    max_selection_rate = max(m['selection_rate'] for m in metrics_by_group.values())
    max_tpr = max(m['tpr'] for m in metrics_by_group.values())
    max_fpr = max(m['fpr'] for m in metrics_by_group.values())
    
    for group, m in metrics_by_group.items():
        m['disparate_impact'] = m['selection_rate'] / (max_selection_rate + 1e-7)
        m['statistical_parity_diff'] = m['selection_rate'] - max_selection_rate
        m['equal_opportunity_diff'] = m['tpr'] - max_tpr
        m['predictive_equality_diff'] = m['fpr'] - max_fpr
        m['average_odds_diff'] = 0.5 * (m['equal_opportunity_diff'] + m['predictive_equality_diff'])
        
    return metrics_by_group
