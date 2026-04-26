from fastapi import FastAPI, Depends, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
import pandas as pd
import io
import os

from database import models, database
from services import bias_analyzer, ai_integration

app = FastAPI(title="Bias Inspector API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/auto-detect")
async def auto_detect_columns(file: UploadFile = File(...)):
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Only CSV files are supported")
    contents = await file.read()
    try:
        df = pd.read_csv(io.BytesIO(contents))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error reading CSV: {str(e)}")
        
    headers = list(df.columns)
    sample = [str(x) for x in list(df.iloc[0].values)] if len(df) > 0 else []
    inferred = ai_integration.infer_dataset_schema(headers, sample)
    return inferred

@app.post("/api/analyze")
async def analyze_dataset(
    file: UploadFile = File(...),
    sensitive_attribute: str = Form(...),
    target_column: str = Form(...),
    prediction_column: str = Form(...),
    generate_predictions: str = Form("false"),
    db: Session = Depends(database.get_db)
):
    contents = await file.read()
    df = pd.read_csv(io.BytesIO(contents))
    
    if generate_predictions.lower() == "true":
        from sklearn.ensemble import RandomForestClassifier
        from sklearn.preprocessing import LabelEncoder
        
        df = df.dropna()
        if target_column not in df.columns:
            raise HTTPException(status_code=400, detail=f"Target column '{target_column}' missing.")
            
        X = df.drop(columns=[target_column])
        y = df[target_column]
        
        for col in X.select_dtypes(include=['object']).columns:
            le = LabelEncoder()
            X[col] = le.fit_transform(X[col].astype(str))
            
        y_encoded = y
        le_y = None
        if y.dtype == 'object':
            le_y = LabelEncoder()
            y_encoded = le_y.fit_transform(y)
            
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        model.fit(X, y_encoded)
        preds = model.predict(X)
        
        if le_y:
            preds = le_y.inverse_transform(preds)
            
        df[prediction_column] = preds
    
    try:
        metrics = bias_analyzer.analyze_bias(df, target_column, prediction_column, sensitive_attribute)
        suggestions = ai_integration.generate_bias_mitigation_suggestions(metrics, sensitive_attribute)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")
        
    run = models.AnalysisRun(
        dataset_name=file.filename,
        sensitive_attribute=sensitive_attribute,
        metrics_json=metrics,
        ai_suggestions_json=suggestions
    )
    db.add(run)
    db.commit()
    db.refresh(run)
    
    return {
        "run_id": run.id,
        "dataset_name": run.dataset_name,
        "metrics": metrics,
        "suggestions": suggestions
    }

STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
if os.path.isdir(STATIC_DIR):
    app.mount("/assets", StaticFiles(directory=os.path.join(STATIC_DIR, "assets")), name="assets")
    
    @app.get("/{full_path:path}")
    async def serve_frontend(full_path: str):
        file_path = os.path.join(STATIC_DIR, full_path)
        if os.path.isfile(file_path):
            return FileResponse(file_path)
        return FileResponse(os.path.join(STATIC_DIR, "index.html"))
