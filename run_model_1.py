"""
Model 1 - Treasury and Financial Risk Model (Botswana context) - INSTALL AND RUN
Open THIS folder in VS Code, open this file and press the Run triangle (top right).
It installs what this model needs (streamlit, pandas, numpy, plotly) and opens the public demo in your browser. Enter any username to sign in; no password is needed.
Stop the app: click the terminal panel and press Ctrl+C.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
print("Installing packages for Model 1 - Treasury and Financial Risk Model (Botswana context) (first time can take a few minutes)...")
subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", os.path.join(HERE, "requirements.txt")])
print("Starting the app... your browser will open.")
subprocess.call([sys.executable, "-m", "streamlit", "run", os.path.join(HERE, "model_1_treasury_dashboard.py")])
