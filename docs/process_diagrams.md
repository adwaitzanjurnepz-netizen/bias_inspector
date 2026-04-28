# System Diagrams

This document contains the visual models for the Bias Inspector project, outlining the core workflows and user interactions.

## Process Flow Diagram
This diagram illustrates the step-by-step workflow of a user interacting with the Bias Inspector application, from uploading a dataset to receiving actionable fairness metrics and mitigation strategies.

```mermaid
flowchart TD
    %% Actors and Inputs
    User((User))
    CSV[CSV Dataset]
    
    %% Steps
    Upload[1. Upload Dataset]
    SchemaDef{2. Define Schema}
    ManualDef[Manual Selection]
    AutoDef[Gemini AI Auto-Detect]
    
    CheckPred{3. Predictions Exist?}
    RawMode[4a. Raw Dataset Mode<br/>Auto-train Random Forest]
    GeneratePred[5a. Generate Predictions]
    
    CalcBias[4b/6. Statistical Bias Engine<br/>Calculate Fairness Metrics]
    
    Advisory[7. AI Advisory Engine<br/>Interpret & Suggest Mitigations]
    
    Store[(8. SQLite Database<br/>Store Analysis Run)]
    
    Dashboard[9. View Results Dashboard]
    
    %% Connections
    User -->|Provides| CSV
    CSV --> Upload
    Upload --> SchemaDef
    
    SchemaDef -->|User selects columns| ManualDef
    SchemaDef -->|Trigger AI| AutoDef
    
    ManualDef --> CheckPred
    AutoDef --> CheckPred
    
    CheckPred -->|No| RawMode
    RawMode --> GeneratePred
    GeneratePred --> CalcBias
    
    CheckPred -->|Yes| CalcBias
    
    CalcBias --> Advisory
    CalcBias --> Store
    Advisory --> Store
    
    Store --> Dashboard
    Dashboard --> User
```

## Use-Case Diagram
This diagram outlines the primary actors and their interactions with the Bias Inspector system's core functionalities.

```mermaid
flowchart LR
    %% Actors
    User((User))
    Gemini([Google Gemini AI])
    
    %% System Boundary
    subgraph "Bias Inspector System"
        direction TB
        UC1(Upload Dataset)
        UC2(Configure Data Schema)
        UC3(Auto-Detect Schema)
        UC4(Run Bias Analysis)
        UC5(Auto-Train Model\nRaw Dataset Mode)
        UC6(Generate Mitigation Advisory)
        UC7(View Analysis Dashboard)
    end
    
    %% Actor-System Interactions
    User --> UC1
    User --> UC2
    User --> UC4
    User --> UC7
    
    UC2 -.->|<<extends>>| UC3
    Gemini --> UC3
    
    UC4 -.->|<<extends if no predictions>>| UC5
    
    UC4 -.->|<<includes>>| UC6
    Gemini --> UC6
```
