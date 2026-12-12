# AI Job Interview Simulator — website

Two sequential questions, then Gemini feedback and a downloadable transcript. Questions are selected from a built-in bank; feedback is generated through the Gemini API. The topic guide is provisional, not verified course transcripts.

## Deploy
Upload the files in this ZIP (not the ZIP itself) to the root of a GitHub repository. Go to https://share.streamlit.io/, create an app from the repository, select branch main and entrypoint app.py. In Advanced settings / Secrets enter:

```toml
GEMINI_API_KEY = "your actual key"
GEMINI_MODEL = "gemini-3.1-flash-lite"
```

Choose a model available under your Google AI Studio account and check its quota/pricing. Never commit your key or personal transcripts. Restrict website access to yourself and your teacher if possible, because visitors can consume your API quota. Complete both questions and download the actual transcript.

## Run locally (optional)
Install requirements with `python -m pip install -r requirements.txt`, configure GEMINI_API_KEY and GEMINI_MODEL as environment variables, and run `python -m streamlit run app.py`. Run tests with `python -m unittest test_interview -v`.
