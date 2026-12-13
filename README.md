# Automated Marketing & Customer Care Platform

**Project Leader:** Hasnain Nawaz  
**Roll No:** BSM-22-06

## Overview
A Generative AI-powered web application for small businesses. It creates:
1. Product descriptions
2. Social media campaign content
3. Professional customer-care replies

## Technology stack
- Python — application logic
- Streamlit — web interface
- Groq API — model API provider
- Llama 3.3 70B Versatile — language model (model availability may change)
- GitHub — source-code hosting
- Streamlit Community Cloud — deployment

## Run locally
1. Install Python 3.10 or newer.
2. Download or clone this repository.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set your API key as an environment variable:
   - Windows PowerShell:
     ```powershell
     $env:GROQ_API_KEY="YOUR_API_KEY"
     ```
   - macOS/Linux:
     ```bash
     export GROQ_API_KEY="YOUR_API_KEY"
     ```
5. Start the application:
   ```bash
   streamlit run app.py
   ```

Never put your API key directly in app.py or commit it to GitHub.

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and upload `app.py` and `requirements.txt`.
2. Open Streamlit Community Cloud and connect your GitHub account.
3. Choose the repository, branch, and `app.py`.
4. In the app's **Secrets** settings, add:
   ```toml
   GROQ_API_KEY = "YOUR_API_KEY"
   ```
5. Deploy. Copy the public app URL for your submission.

## Demo flow (about 60–90 seconds)
- Open the app and show the three services in the sidebar.
- Generate a product description using a sample product and features.
- Generate a social media campaign.
- Paste a sample customer question and generate a professional reply.
- Show the download result button.

## Presentation recording (4–5 minutes)
Use the accompanying presentation slides. Record your screen and voice using Zoom or another screen recorder. Share the final recording link from a platform you control.

## Submission links — fill after publishing
- Deployed application: [Add your Streamlit app URL]
- GitHub source code: [Add your GitHub repository URL]
- Presentation slides: [Add your uploaded PPTX/PDF URL]
- Presentation video: [Add your recording URL]

## Important limitations
This is an academic prototype. Generated content must be checked by a person before publication. The app does not automatically post to social platforms, send customer messages, or connect to a store database.
