# Science Care — Student Assistant Expert System

A rule-based educational expert system built with **Experta** and **Streamlit** to help students diagnose learning gaps and master **Physics** (Newton's Second Law, Ohm's Law) and **Chemistry** (Chemical Equations, Mole Concept).

## Project Structure

- `app.py` — Streamlit web GUI (Home hero, Topic Selection, Diagnostic & Adaptive Practice, Study Guide)
- `expert_engine.py` — `experta` KnowledgeEngine rules, knowledge base (`KB`), adaptive exercises (`EXERCISES`), misconception diagnosis (`WRONG`), simplified explanations (`SIMPLE`), and retry questions (`RETRY`)
- `illustrations.py` — Custom inline SVG illustrations
- `requirements.txt` — Python dependencies for local run & cloud deployment
- `.streamlit/config.toml` — Light blue theme configuration
- `test_engine.py` — Unit tests for the inference engine and knowledge base

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy & Publish Online (Free)

### Option 1: Streamlit Community Cloud (Recommended)
1. Push this project folder to a **GitHub repository**.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
3. Click **New app**, choose your repository and branch, and set the main file path to `app.py`.
4. Click **Deploy** — Streamlit Cloud will install `requirements.txt` and publish your live public URL.

### Option 2: Hugging Face Spaces
1. Create a new Space on [huggingface.co/spaces](https://huggingface.co/spaces) and choose **Streamlit** as the SDK.
2. Upload `app.py`, `expert_engine.py`, `illustrations.py`, `requirements.txt`, and `.streamlit/config.toml`.
3. Your app builds and publishes automatically.
