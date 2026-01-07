# Deployment Guide: Streamlit Cloud

Because Streamlit Cloud is a frontend hosting service, we combined the backend/frontend into a single robust file: **`streamlit_app.py`**. Use this file for deployment.

## Phase 1: Push to GitHub

1.  **Initialize Git** (if you haven't):
    ```bash
    cd tts-gui-app
    git init
    git add .
    git commit -m "Ready for deploy"
    ```
2.  **Create a Repo**: Go to [GitHub.com/new](https://github.ne/new) and create a repository named `tts-voice-app`.
3.  **Push Code**:
    ```bash
    git remote add origin https://github.com/YOUR_USERNAME/tts-voice-app.git
    git branch -M main
    git push -u origin main
    ```

## Phase 2: Deploy on Streamlit Cloud

1.  Go to **[share.streamlit.io](https://share.streamlit.io/)**.
2.  Click **"New app"**.
3.  Select your repository (`tts-voice-app`) and branch (`main`).
4.  **Important**: Change "Main file path" to:
    ```
    streamlit_app.py
    ```
5.  Click **"Deploy!"**.

## Phase 3: Add API Key (Secrets)

The app will fail initially because it doesn't have your API key.

1.  On your deployed app dashboard, click **"Manage app"** (bottom right) or the **Settings** menu.
2.  Click the **⋮** menu next to your app -> **Settings**.
3.  Go to the **Secrets** tab.
4.  Paste this:
    ```toml
    OPENAI_API_KEY = "sk-proj-..."
    ```
5.  Click **Save**. The app will restart and work perfectly!
