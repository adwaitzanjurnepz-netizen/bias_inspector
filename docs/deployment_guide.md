# Google Cloud Run Deployment Guide

Deploying the Bias Inspector to Google Cloud Run takes only a few simple steps. Because we've bundled everything into a multi-stage Dockerfile (where the Node frontend is built and served directly by the Python backend), you only need to deploy **one** service!

## Prerequisites

1.  **Google Cloud Account:** Ensure you have a Google Cloud project with billing enabled.
2.  **Google Cloud CLI (`gcloud`):** Install the gcloud CLI on your Windows computer.
3.  **Docker Desktop:** (Optional but recommended) Useful if you want to test the full production build locally before submitting to the cloud.

## Step 1: Open the Console
Open your PowerShell or terminal and navigate to your project directory:
```powershell
cd d:\solution\bias_inspector
```

## Step 2: Authenticate with Google Cloud
Log in to your Google account and set your active project:
```powershell
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
```
*(Replace `YOUR_PROJECT_ID` with the actual ID of your Google Cloud Project).*

## Step 3: Deploy to Cloud Run
Google Cloud Run has an amazing feature where it can read our `Dockerfile`, build the image, and deploy it all in a single command. 

Run the following command. When prompted, answer `y` to enable any necessarily APIs (like Cloud Build and Cloud Run).

```powershell
gcloud run deploy bias-inspector `
  --source . `
  --region us-central1 `
  --allow-unauthenticated `
  --set-env-vars GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
```

**What exactly is happening here?**
*   `--source .`: Tells GCP to look for our `Dockerfile` in the current folder and build both the React frontend and Python backend.
*   `--region us-central1`: Deploys the servers to the US Central region.
*   `--allow-unauthenticated`: Makes the website public so the hackathon judges can access the URL!
*   `--set-env-vars`: This explicitly injects your secret Gemini API key into the environment so the Python server can read it safely via `os.environ.get("GEMINI_API_KEY")`.

## Step 4: Access Your Live MVP
After about 3-5 minutes, the console will output a Service URL that looks like this:
`https://bias-inspector-abcdef123-uc.a.run.app`

That is your live MVP! Because the frontend code `UploadWizard.jsx` uses relative fetching (`fetch('/api/analyze')`), it will automatically detect the new `run.app` link name and connect securely to the backend without any code changes needed!
