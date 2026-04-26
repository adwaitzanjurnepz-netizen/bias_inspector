import React from 'react';

const Dashboard = ({ runData }) => {
  const { dataset_name, metrics, suggestions } = runData;
  const groups = Object.keys(metrics);

  return (
    <div className="fade-in">
      <div style={{ marginBottom: '2rem' }}>
        <h2 style={{ margin: 0 }}>Analysis Results</h2>
        <p style={{ color: 'var(--text-secondary)' }}>Dataset: {dataset_name}</p>
      </div>

      <h3 style={{ borderBottom: '1px solid var(--border-color)', paddingBottom: '0.5rem' }}>Demographic Metrics</h3>
      <div className="dashboard-grid" style={{ marginBottom: '3rem' }}>
        {groups.map(group => {
          const groupMetrics = metrics[group];
          const isBiased = groupMetrics.disparate_impact < 0.8 || groupMetrics.equal_opportunity_diff < -0.1;
          
          return (
            <div key={group} className="metric-card">
              <h4 style={{ margin: '0 0 1rem 0', fontSize: '1.2rem', color: isBiased ? 'var(--warning)' : 'var(--text-primary)' }}>
                Group: {group} {isBiased && '⚠️'}
              </h4>
              <div style={{ display: 'grid', gridTemplateColumns: '1fr 1fr', gap: '1rem' }}>
                <div>
                  <div className="metric-title">Disparate Impact</div>
                  <div className={`metric-value ${groupMetrics.disparate_impact < 0.8 ? 'metric-warning' : 'metric-ok'}`}>
                    {groupMetrics.disparate_impact.toFixed(2)}
                  </div>
                </div>
                <div>
                  <div className="metric-title">Eq. Opp Difference</div>
                  <div className={`metric-value ${groupMetrics.equal_opportunity_diff < -0.1 ? 'metric-warning' : 'metric-ok'}`}>
                    {groupMetrics.equal_opportunity_diff.toFixed(2)}
                  </div>
                </div>
                <div>
                  <div className="metric-title">False Pos. Rate</div>
                  <div style={{ fontSize: '1.5rem', fontWeight: 600 }}>
                    {(groupMetrics.fpr * 100).toFixed(1)}%
                  </div>
                </div>
                <div>
                  <div className="metric-title">Selection Rate</div>
                  <div style={{ fontSize: '1.5rem', fontWeight: 600 }}>
                    {(groupMetrics.selection_rate * 100).toFixed(1)}%
                  </div>
                </div>
              </div>
            </div>
          );
        })}
      </div>

      <h3 style={{ borderBottom: '1px solid var(--border-color)', paddingBottom: '0.5rem' }}>AI Mitigation Suggestions</h3>
      <div className="suggestions-box">
        <h3 style={{ marginTop: 0, marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem', color: 'var(--success)' }}>
          ✨ Insights & Fixes
        </h3>
        <ul style={{ lineHeight: '1.6', margin: 0, paddingLeft: '1.5rem' }}>
          {suggestions.map((sug, i) => (
            <li key={i} style={{ marginBottom: '1rem' }}>{sug}</li>
          ))}
        </ul>
      </div>
    </div>
  );
};

export default Dashboard;
