# Dharmic Imposter — Streamlit edition

A Python Streamlit recreation of the Dharmic Imposter pass-the-phone Jain word game. The original static website can be kept alongside this app if you add its files to the repository.

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv venv
# Windows Command Prompt: venv\\Scripts\\activate.bat
# Windows PowerShell: .\\venv\\Scripts\\Activate.ps1
# macOS/Linux: source venv/bin/activate
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit, usually http://localhost:8501.

## Deploy

Deploy with [Streamlit Community Cloud](https://share.streamlit.io/). Select this repository, branch `main`, and main file path `app.py`.

## Included features

- 3–24 players and random imposter assignment
- Private sequential word reveal and handoff
- 14 built-in Jain word pairs
- Custom word pairs during the active session
- Searchable Jain dictionary
- Responsive dark purple and gold styling

## Storage note

Game state and custom word pairs are stored in Streamlit session state. Custom pairs are not persisted between sessions or shared between visitors. A database can be added if persistent shared data is needed.
