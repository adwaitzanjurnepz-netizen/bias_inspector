import React, { useState } from 'react';
import UploadWizard from './components/UploadWizard';
import Dashboard from './components/Dashboard';

function App() {
  const [currentRun, setCurrentRun] = useState(null);

  return (
    <div className="app-container">
      <header className="app-header">
        <div className="logo-container">
          <div className="logo-icon"></div>
          <h1>Bias Inspector</h1>
        </div>
        <nav>
          <button className="nav-btn" onClick={() => setCurrentRun(null)}>New Analysis</button>
        </nav>
      </header>
      
      <main className="main-content fade-in">
        {!currentRun ? (
          <UploadWizard onAnalysisComplete={(data) => setCurrentRun(data)} />
        ) : (
          <Dashboard runData={currentRun} />
        )}
      </main>
    </div>
  );
}

export default App;
