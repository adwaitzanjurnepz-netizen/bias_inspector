import React, { useState } from 'react';

const UploadWizard = ({ onAnalysisComplete }) => {
  const [file, setFile] = useState(null);
  const [sensitiveAttribute, setSensitiveAttribute] = useState('Gender');
  const [targetColumn, setTargetColumn] = useState('Loan_Approved_True');
  const [predictionColumn, setPredictionColumn] = useState('Loan_Approved_Pred');
  const [generatePredictions, setGeneratePredictions] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const handleAutoDetect = async () => {
    if (!file) {
      setError('Please select a CSV file first to auto-detect columns.');
      return;
    }
    setLoading(true);
    setError('');
    
    const formData = new FormData();
    formData.append('file', file);
    
    try {
      const res = await fetch('/api/auto-detect', {
        method: 'POST',
        body: formData,
      });
      const apiUrl = res.ok ? '/api/auto-detect' : 'http://localhost:8000/api/auto-detect';
      const actualRes = await fetch(apiUrl, { method: 'POST', body: formData });
      
      if (!actualRes.ok) throw new Error("Failed to auto-detect columns");
      
      const data = await actualRes.json();
      if (data.sensitive_attribute) setSensitiveAttribute(data.sensitive_attribute);
      if (data.target_column) setTargetColumn(data.target_column);
      if (data.prediction_column) setPredictionColumn(data.prediction_column);
    } catch (err) {
      setError('Gemini Auto-Detect Failed: ' + err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) {
      setError('Please select a CSV file.');
      return;
    }

    setLoading(true);
    setError('');

    const formData = new FormData();
    formData.append('file', file);
    formData.append('sensitive_attribute', sensitiveAttribute);
    formData.append('target_column', targetColumn);
    formData.append('prediction_column', predictionColumn);
    formData.append('generate_predictions', generatePredictions.toString());

    try {
      const res = await fetch('/api/analyze', { method: 'POST', body: formData }).catch(() => fetch('http://localhost:8000/api/analyze', { method: 'POST', body: formData }));
      
      if (!res.ok) {
        const errData = await res.json().catch(() => ({detail: "Server error"}));
        throw new Error(errData.detail || 'Analysis failed');
      }

      const data = await res.json();
      onAnalysisComplete(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="glass-panel fade-in" style={{ maxWidth: '600px', margin: '0 auto' }}>
      <h2 style={{ marginTop: 0, marginBottom: '2rem' }}>Inspect Model Unfairness</h2>
      <p style={{ color: 'var(--text-secondary)', marginBottom: '2rem' }}>
        Upload your dataset to measure hidden bias. True Positive Rates, False Positive Rates, and advanced disparity metrics will be calculated by our engine and interpreted by Gemini AI.
      </p>

      {error && (
        <div style={{ color: 'var(--danger)', marginBottom: '1rem', padding: '1rem', border: '1px solid var(--danger)', borderRadius: '6px' }}>
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit}>
        <div className="form-group" style={{ display: 'flex', gap: '1rem', alignItems: 'end' }}>
          <div style={{ flex: 1 }}>
            <label>Dataset (CSV format)</label>
            <input type="file" accept=".csv" onChange={handleFileChange} required />
          </div>
          <button type="button" onClick={handleAutoDetect} className="btn-primary" style={{ background: 'var(--glass-bg)', border: '1px solid var(--glass-border)', color: 'var(--accent-primary)', flex: '0.8' }}>
            ✨ Auto-Detect 
          </button>
        </div>

        <div className="form-group" style={{ padding: '1rem', background: 'rgba(59, 130, 246, 0.05)', border: '1px solid rgba(59, 130, 246, 0.2)', borderRadius: '6px', marginBottom: '1.5rem' }}>
          <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem', margin: 0, cursor: 'pointer', color: 'var(--accent-primary)' }}>
            <input 
              type="checkbox" 
              checked={generatePredictions}
              onChange={(e) => setGeneratePredictions(e.target.checked)}
              style={{ width: 'auto' }}
            />
            Raw Dataset Mode (Train an AI to test)
          </label>
          {generatePredictions && (
            <small style={{ display: 'block', marginTop: '0.5rem', color: 'var(--text-secondary)' }}>
              Because your dataset doesn't have existing model predictions, we will rapidly train a Random Forest on your data under the hood. Whatever you type in `Prediction Column` below will be created and used automatically!
            </small>
          )}
        </div>

        <div className="form-group">
          <label>Sensitive Attribute Column</label>
          <input 
            type="text" 
            value={sensitiveAttribute} 
            onChange={(e) => setSensitiveAttribute(e.target.value)} 
            placeholder="e.g., Race, Age, Gender"
            required 
          />
        </div>

        <div className="form-group" style={{ display: 'flex', gap: '1rem' }}>
          <div style={{ flex: 1 }}>
            <label>True Target Column</label>
            <input 
              type="text" 
              value={targetColumn} 
              onChange={(e) => setTargetColumn(e.target.value)} 
              placeholder="e.g., Loan_Approved_True"
              required 
            />
          </div>
          <div style={{ flex: 1 }}>
            <label>Prediction Column</label>
            <input 
              type="text" 
              value={predictionColumn} 
              onChange={(e) => setPredictionColumn(e.target.value)} 
              placeholder="e.g., Loan_Approved_Pred"
              required 
            />
          </div>
        </div>

        <button type="submit" className="btn-primary" disabled={loading} style={{ marginTop: '1rem' }}>
          {loading ? (
            <div style={{ display: 'flex', justifyContent: 'center', alignItems: 'center', gap: '0.5rem' }}>
              <div className="spinner"></div> Working...
            </div>
          ) : (
            'Run Bias Inspection'
          )}
        </button>
      </form>
    </div>
  );
};

export default UploadWizard;
