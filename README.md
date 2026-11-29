# Treasury & Financial Risk Model (Public Demo)

A Streamlit educational treasury and foreign-exchange risk model for Botswana, South Africa, the United Kingdom and the United States.

## Sign-in

Visitors type any username and click **Sign in**. No password or secrets file is required. The username is only used for the greeting and the account menu (which also has **Log out**). It is not authentication: anyone can enter any username, so do not enter confidential or personal information.

## Features

- Overview, Foreign Currency Risk, Charts and Map sections, plus a credit rating scale pop-up.
- Market selector (All markets, Botswana, South Africa, United Kingdom, United States) and display currency (BWP, ZAR, GBP, USD).
- Forward, futures, options, swap and money market hedge calculators with hedged vs unhedged comparison.
- Cash forecast with best, expected and worst cases and a minimum-liquidity floor.

## Run locally

```bash
python -m pip install -r requirements.txt
python -m streamlit run model_1_treasury_dashboard.py
```

## Deploy

Use Streamlit Community Cloud with `model_1_treasury_dashboard.py` as the main file. No secrets are needed.

## Data and limitations

Built-in values are illustrative sample data. Retrieved Frankfurter rates are daily reference/mid rates, not executable quotes. The calculators are educational decision-support models, not financial advice.
