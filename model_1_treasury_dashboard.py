"""
MODEL 1 - Treasury & Financial Risk Model (Botswana context)
Overview + Foreign Currency Risk + Charts + Map, for Botswana, South Africa, the UK and the USA.

HOW TO RUN (after the one-time install):
    streamlit run model_1_treasury_dashboard.py
(or simply run run_model_1.py with the VS Code Run button)

This file is self-contained: all data is inside it. Edit CFG below to change markets, entities, rates or datasets.
Home market is Botswana (BWP). The UK store data from the earlier version now sits in Botswana, converted at an
illustrative 1 GBP = 18 BWP. All figures are illustrative sample data.
"""
CFG = {'title': 'Treasury & Financial Risk Model',
 'user': 'Guest',
 'tabs': ['overview', 'fx', 'charts', 'map'],
 'currencies': ['BWP', 'ZAR', 'GBP', 'USD'],
 'symbols': {'BWP': 'P', 'ZAR': 'R', 'GBP': '£', 'USD': '$'},
 'ref_rates_per_usd': {'USD': 1.0, 'BWP': 13.6, 'ZAR': 17.9, 'GBP': 0.75},
 'default_rates': {'BWP': [2.0, 6.5], 'ZAR': [6.5, 10.5], 'GBP': [3.5, 6.0], 'USD': [3.8, 7.0]},
 'accounts': ['Operating', 'Payroll', 'Collections', 'Loans', 'Petty cash'],
 'home_market': 'Botswana',
 'map_all': {'lat': 18.0, 'lon': 10.0, 'zoom': 0.9},
 'markets': {'Botswana': {'ccy': 'BWP',
                          'scale': 2.0,
                          'map': {'lat': -22.3, 'lon': 24.7, 'zoom': 4.9},
                          'entities': [{'name': 'Gaborone store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Gaborone',
                                        'lon': 25.9086,
                                        'lat': -24.6541,
                                        'rev': 58.91},
                                       {'name': 'Francistown store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Francistown',
                                        'lon': 27.5084,
                                        'lat': -21.17,
                                        'rev': 70.64},
                                       {'name': 'Maun store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Maun',
                                        'lon': 23.4167,
                                        'lat': -19.9833,
                                        'rev': 48.56},
                                       {'name': 'Kasane store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Kasane',
                                        'lon': 25.15,
                                        'lat': -17.8,
                                        'rev': 82.68},
                                       {'name': 'Palapye store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Palapye',
                                        'lon': 27.125,
                                        'lat': -22.546,
                                        'rev': 43.36},
                                       {'name': 'Serowe store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Serowe',
                                        'lon': 26.7103,
                                        'lat': -22.3877,
                                        'rev': 89.38},
                                       {'name': 'Lobatse store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Lobatse',
                                        'lon': 25.6767,
                                        'lat': -25.2247,
                                        'rev': 61.31},
                                       {'name': 'Selebi-Phikwe store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Selebi-Phikwe',
                                        'lon': 27.8427,
                                        'lat': -21.9794,
                                        'rev': 73.93},
                                       {'name': 'Molepolole store - Toiletries',
                                        'sector': 'Retail department',
                                        'city': 'Molepolole',
                                        'lon': 25.495,
                                        'lat': -24.4066,
                                        'rev': 52.08}],
                          'datasets': {'Gaborone monthly revenue': {'labels': ['Aug 2022',
                                                                               'Sep 2022',
                                                                               'Oct 2022',
                                                                               'Nov 2022',
                                                                               'Dec 2022',
                                                                               'Jan 2023',
                                                                               'Feb 2023',
                                                                               'Mar 2023',
                                                                               'Apr 2023',
                                                                               'May 2023',
                                                                               'Jun 2023',
                                                                               'Jul 2023',
                                                                               'Aug 2023',
                                                                               'Sep 2023',
                                                                               'Oct 2023',
                                                                               'Nov 2023',
                                                                               'Dec 2023',
                                                                               'Jan 2024',
                                                                               'Feb 2024',
                                                                               'Mar 2024',
                                                                               'Apr 2024',
                                                                               'May 2024',
                                                                               'Jun 2024',
                                                                               'Jul 2024',
                                                                               'Aug 2024',
                                                                               'Sep 2024',
                                                                               'Oct 2024',
                                                                               'Nov 2024',
                                                                               'Dec 2024',
                                                                               'Jan 2025',
                                                                               'Feb 2025',
                                                                               'Mar 2025',
                                                                               'Apr 2025',
                                                                               'May 2025',
                                                                               'Jun 2025',
                                                                               'Jul 2025'],
                                                                    'values': [4217.94,
                                                                               4095.9,
                                                                               7436.34,
                                                                               7152.84,
                                                                               10441.8,
                                                                               4546.44,
                                                                               6295.5,
                                                                               4710.42,
                                                                               4410.18,
                                                                               2250.18,
                                                                               2937.6,
                                                                               2149.38,
                                                                               2397.06,
                                                                               2495.88,
                                                                               4001.76,
                                                                               4825.98,
                                                                               6390.36,
                                                                               2929.5,
                                                                               4169.52,
                                                                               4523.94,
                                                                               4018.14,
                                                                               2087.82,
                                                                               2281.86,
                                                                               2016.18,
                                                                               4145.76,
                                                                               4567.86,
                                                                               7225.92,
                                                                               6646.86,
                                                                               9452.52,
                                                                               4444.02,
                                                                               6322.5,
                                                                               4348.44,
                                                                               4369.32,
                                                                               2319.84,
                                                                               2876.04,
                                                                               2189.88],
                                                                    'money': '000',
                                                                    'xt': 'Month',
                                                                    'yt': 'Revenue',
                                                                    'note': 'Aug 2022 - Jul 2025. Your FAB workbook '
                                                                            'figures, converted from GBP at an '
                                                                            'illustrative 1 GBP = 18 BWP.'},
                                       'Gaborone department split 2024-25': {'labels': ['Accessories',
                                                                                        'Clothing',
                                                                                        'Entertainment',
                                                                                        'Foodhall',
                                                                                        'Furnishings',
                                                                                        'Furniture',
                                                                                        'Household',
                                                                                        'Restaurant',
                                                                                        'Stationery',
                                                                                        'Toiletries'],
                                                                             'values': [188641.26,
                                                                                        426168.36,
                                                                                        624315.78,
                                                                                        84763.44,
                                                                                        285485.22,
                                                                                        207971.28,
                                                                                        485046.0,
                                                                                        108597.24,
                                                                                        26530.56,
                                                                                        58908.96],
                                                                             'money': '000',
                                                                             'xt': 'Department',
                                                                             'yt': 'Revenue'},
                                       'Floor size': {'labels': ['Gaborone',
                                                                 'Francistown',
                                                                 'Maun',
                                                                 'Kasane',
                                                                 'Palapye',
                                                                 'Serowe',
                                                                 'Lobatse',
                                                                 'Selebi-Phikwe',
                                                                 'Molepolole'],
                                                      'values': [9000,
                                                                 7700,
                                                                 7000,
                                                                 8000,
                                                                 6800,
                                                                 8200,
                                                                 7200,
                                                                 7800,
                                                                 6000],
                                                      'unit': 'sq ft',
                                                      'xt': 'Location',
                                                      'yt': 'Floor size'}}},
             'South Africa': {'ccy': 'ZAR',
                              'scale': 4.0,
                              'map': {'lat': -29.0, 'lon': 25.0, 'zoom': 4.3},
                              'entities': [{'name': 'Johannesburg subsidiary',
                                            'sector': 'Retail subsidiary',
                                            'city': 'Johannesburg',
                                            'lon': 28.0473,
                                            'lat': -26.2041,
                                            'rev': 142.5},
                                           {'name': 'Cape Town subsidiary',
                                            'sector': 'Retail subsidiary',
                                            'city': 'Cape Town',
                                            'lon': 18.4241,
                                            'lat': -33.9249,
                                            'rev': 118.3},
                                           {'name': 'Durban subsidiary',
                                            'sector': 'Retail subsidiary',
                                            'city': 'Durban',
                                            'lon': 31.0218,
                                            'lat': -29.8587,
                                            'rev': 96.8},
                                           {'name': 'Pretoria subsidiary',
                                            'sector': 'Retail subsidiary',
                                            'city': 'Pretoria',
                                            'lon': 28.2293,
                                            'lat': -25.7479,
                                            'rev': 74.2},
                                           {'name': 'Gqeberha subsidiary',
                                            'sector': 'Retail subsidiary',
                                            'city': 'Gqeberha',
                                            'lon': 25.6022,
                                            'lat': -33.9608,
                                            'rev': 51.6}],
                              'datasets': {'Johannesburg monthly revenue': {'labels': ['Aug 2022',
                                                                                       'Sep 2022',
                                                                                       'Oct 2022',
                                                                                       'Nov 2022',
                                                                                       'Dec 2022',
                                                                                       'Jan 2023',
                                                                                       'Feb 2023',
                                                                                       'Mar 2023',
                                                                                       'Apr 2023',
                                                                                       'May 2023',
                                                                                       'Jun 2023',
                                                                                       'Jul 2023',
                                                                                       'Aug 2023',
                                                                                       'Sep 2023',
                                                                                       'Oct 2023',
                                                                                       'Nov 2023',
                                                                                       'Dec 2023',
                                                                                       'Jan 2024',
                                                                                       'Feb 2024',
                                                                                       'Mar 2024',
                                                                                       'Apr 2024',
                                                                                       'May 2024',
                                                                                       'Jun 2024',
                                                                                       'Jul 2024',
                                                                                       'Aug 2024',
                                                                                       'Sep 2024',
                                                                                       'Oct 2024',
                                                                                       'Nov 2024',
                                                                                       'Dec 2024',
                                                                                       'Jan 2025',
                                                                                       'Feb 2025',
                                                                                       'Mar 2025',
                                                                                       'Apr 2025',
                                                                                       'May 2025',
                                                                                       'Jun 2025',
                                                                                       'Jul 2025'],
                                                                            'values': [10144.84,
                                                                                       9978.99,
                                                                                       18904.11,
                                                                                       17231.3,
                                                                                       25282.34,
                                                                                       11113.1,
                                                                                       14652.46,
                                                                                       11410.73,
                                                                                       10834.44,
                                                                                       5634.52,
                                                                                       6759.92,
                                                                                       5076.66,
                                                                                       5513.64,
                                                                                       6261.84,
                                                                                       9904.91,
                                                                                       11032.21,
                                                                                       16352.66,
                                                                                       7481.64,
                                                                                       10272.31,
                                                                                       11095.11,
                                                                                       9320.34,
                                                                                       4756.48,
                                                                                       5538.59,
                                                                                       4619.34,
                                                                                       9655.73,
                                                                                       10707.42,
                                                                                       16493.74,
                                                                                       16009.08,
                                                                                       22702.35,
                                                                                       11191.76,
                                                                                       15329.14,
                                                                                       10695.9,
                                                                                       10569.04,
                                                                                       5721.06,
                                                                                       6921.48,
                                                                                       5156.27],
                                                                            'money': '000',
                                                                            'xt': 'Month',
                                                                            'yt': 'Revenue',
                                                                            'note': 'Illustrative sample series '
                                                                                    'built on the same seasonal '
                                                                                    'pattern.'}}},
             'United Kingdom': {'ccy': 'GBP',
                                'scale': 0.3,
                                'map': {'lat': 54.2, 'lon': -2.7, 'zoom': 4.7},
                                'entities': [{'name': 'London sourcing office',
                                              'sector': 'Sourcing & procurement',
                                              'city': 'London',
                                              'lon': -0.1278,
                                              'lat': 51.5074,
                                              'rev': 6.9},
                                             {'name': 'Manchester sourcing office',
                                              'sector': 'Sourcing & procurement',
                                              'city': 'Manchester',
                                              'lon': -2.2426,
                                              'lat': 53.4808,
                                              'rev': 4.4},
                                             {'name': 'Glasgow sourcing office',
                                              'sector': 'Sourcing & procurement',
                                              'city': 'Glasgow',
                                              'lon': -4.2518,
                                              'lat': 55.8642,
                                              'rev': 3.1}],
                                'datasets': {'London monthly revenue': {'labels': ['Aug 2022',
                                                                                   'Sep 2022',
                                                                                   'Oct 2022',
                                                                                   'Nov 2022',
                                                                                   'Dec 2022',
                                                                                   'Jan 2023',
                                                                                   'Feb 2023',
                                                                                   'Mar 2023',
                                                                                   'Apr 2023',
                                                                                   'May 2023',
                                                                                   'Jun 2023',
                                                                                   'Jul 2023',
                                                                                   'Aug 2023',
                                                                                   'Sep 2023',
                                                                                   'Oct 2023',
                                                                                   'Nov 2023',
                                                                                   'Dec 2023',
                                                                                   'Jan 2024',
                                                                                   'Feb 2024',
                                                                                   'Mar 2024',
                                                                                   'Apr 2024',
                                                                                   'May 2024',
                                                                                   'Jun 2024',
                                                                                   'Jul 2024',
                                                                                   'Aug 2024',
                                                                                   'Sep 2024',
                                                                                   'Oct 2024',
                                                                                   'Nov 2024',
                                                                                   'Dec 2024',
                                                                                   'Jan 2025',
                                                                                   'Feb 2025',
                                                                                   'Mar 2025',
                                                                                   'Apr 2025',
                                                                                   'May 2025',
                                                                                   'Jun 2025',
                                                                                   'Jul 2025'],
                                                                        'values': [521.21,
                                                                                   459.05,
                                                                                   821.23,
                                                                                   887.94,
                                                                                   1176.71,
                                                                                   508.28,
                                                                                   750.79,
                                                                                   541.51,
                                                                                   540.71,
                                                                                   255.08,
                                                                                   363.05,
                                                                                   246.3,
                                                                                   284.18,
                                                                                   307.5,
                                                                                   479.15,
                                                                                   594.02,
                                                                                   767.2,
                                                                                   324.54,
                                                                                   510.73,
                                                                                   535.58,
                                                                                   459.95,
                                                                                   235.45,
                                                                                   278.49,
                                                                                   238.5,
                                                                                   511.11,
                                                                                   552.62,
                                                                                   893.21,
                                                                                   784.74,
                                                                                   1133.53,
                                                                                   527.54,
                                                                                   719.08,
                                                                                   537.25,
                                                                                   500.26,
                                                                                   280.89,
                                                                                   355.25,
                                                                                   261.14],
                                                                        'money': '000',
                                                                        'xt': 'Month',
                                                                        'yt': 'Revenue',
                                                                        'note': 'Illustrative sample series built on '
                                                                                'the same seasonal pattern.'}}},
             'United States': {'ccy': 'USD',
                               'scale': 0.4,
                               'map': {'lat': 38.5, 'lon': -96.0, 'zoom': 2.9},
                               'entities': [{'name': 'New York trading hub',
                                             'sector': 'Imports & trading',
                                             'city': 'New York',
                                             'lon': -74.006,
                                             'lat': 40.7128,
                                             'rev': 8.2},
                                            {'name': 'Houston trading hub',
                                             'sector': 'Imports & trading',
                                             'city': 'Houston',
                                             'lon': -95.3698,
                                             'lat': 29.7604,
                                             'rev': 5.6},
                                            {'name': 'Los Angeles trading hub',
                                             'sector': 'Imports & trading',
                                             'city': 'Los Angeles',
                                             'lon': -118.2437,
                                             'lat': 34.0522,
                                             'rev': 4.9}],
                               'datasets': {'New York monthly revenue': {'labels': ['Aug 2022',
                                                                                    'Sep 2022',
                                                                                    'Oct 2022',
                                                                                    'Nov 2022',
                                                                                    'Dec 2022',
                                                                                    'Jan 2023',
                                                                                    'Feb 2023',
                                                                                    'Mar 2023',
                                                                                    'Apr 2023',
                                                                                    'May 2023',
                                                                                    'Jun 2023',
                                                                                    'Jul 2023',
                                                                                    'Aug 2023',
                                                                                    'Sep 2023',
                                                                                    'Oct 2023',
                                                                                    'Nov 2023',
                                                                                    'Dec 2023',
                                                                                    'Jan 2024',
                                                                                    'Feb 2024',
                                                                                    'Mar 2024',
                                                                                    'Apr 2024',
                                                                                    'May 2024',
                                                                                    'Jun 2024',
                                                                                    'Jul 2024',
                                                                                    'Aug 2024',
                                                                                    'Sep 2024',
                                                                                    'Oct 2024',
                                                                                    'Nov 2024',
                                                                                    'Dec 2024',
                                                                                    'Jan 2025',
                                                                                    'Feb 2025',
                                                                                    'Mar 2025',
                                                                                    'Apr 2025',
                                                                                    'May 2025',
                                                                                    'Jun 2025',
                                                                                    'Jul 2025'],
                                                                         'values': [592.08,
                                                                                    579.19,
                                                                                    1074.5,
                                                                                    969.05,
                                                                                    1479.96,
                                                                                    662.53,
                                                                                    919.31,
                                                                                    631.01,
                                                                                    625.06,
                                                                                    317.62,
                                                                                    409.07,
                                                                                    315.93,
                                                                                    334.8,
                                                                                    345.14,
                                                                                    586.69,
                                                                                    682.7,
                                                                                    868.31,
                                                                                    398.45,
                                                                                    580.12,
                                                                                    595.91,
                                                                                    566.54,
                                                                                    298.85,
                                                                                    314.81,
                                                                                    292.32,
                                                                                    606.72,
                                                                                    640.08,
                                                                                    1027.72,
                                                                                    882.73,
                                                                                    1245.67,
                                                                                    654.23,
                                                                                    857.31,
                                                                                    584.47,
                                                                                    637.15,
                                                                                    332.6,
                                                                                    382.24,
                                                                                    298.3],
                                                                         'money': '000',
                                                                         'xt': 'Month',
                                                                         'yt': 'Revenue',
                                                                         'note': 'Illustrative sample series built '
                                                                                 'on the same seasonal pattern.'}}}},
 'footer': 'Analytical decision support only; review assumptions, data quality and proposed mitigations before '
           'action.'}

# =====================================================================
#  APP CODE
# =====================================================================
import datetime as dt
import json
import math
import random
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

try:
    from zoneinfo import ZoneInfo
    TZ = ZoneInfo("Africa/Gaborone")
except Exception:  # tzdata missing (some Windows installs): fall back to the computer's own time zone
    TZ = None

C = CFG
CURRENCIES = C["currencies"]
SYM = C["symbols"]
ALL = "All markets"
DEF_RATES = {k: tuple(v) for k, v in C["default_rates"].items()}

# Palette: navy for text and axes, system colours for meaning (green = good / best, red = bad / worst).
NAVY, BLUE, BLUE2 = "#0B1F3A", "#007AFF", "#0A3D91"
GREEN, ORANGE, RED = "#22A65A", "#FF9500", "#E5322D"
GRID = "#D9E6F7"
PAL = [BLUE, BLUE2, "#5AC8FA", "#AF52DE", GREEN, ORANGE, "#FF2D55", "#30B0C7"]
FONT = '-apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", "Segoe UI", Arial, sans-serif'
NAMES = {"overview": "Overview", "fx": "Foreign Currency Risk", "charts": "Charts", "map": "Map"}
INSTRUMENTS = ["Forward contract", "Currency futures", "Currency options", "Currency swap", "Money market hedge"]
BASIS = ["Simple interest", "Compound interest"]
FC_ORDER = ["USD", "GBP", "ZAR", "BWP"]          # order offered for the foreign currency (USD first)
RT = [
    ("AAA", "Aaa", "AAA", "Prime", "#d9ead3"),
    ("AA+", "Aa1", "AA+", "High grade", "#d9ead3"),
    ("AA", "Aa2", "AA", "High grade", "#d9ead3"),
    ("AA-", "Aa3", "AA-", "High grade", "#d9ead3"),
    ("A+", "A1", "A+", "Upper-medium grade", "#d9ead3"),
    ("A", "A2", "A", "Upper-medium grade", "#d9ead3"),
    ("A-", "A3", "A-", "Upper-medium grade", "#d9ead3"),
    ("BBB+", "Baa1", "BBB+", "Lower-medium grade", "#cfe2f3"),
    ("BBB", "Baa2", "BBB", "Lower-medium grade", "#cfe2f3"),
    ("BBB-", "Baa3", "BBB-", "Lowest investment grade", "#cfe2f3"),
    ("BB+", "Ba1", "BB+", "Non-investment grade", "#fff2cc"),
    ("BB", "Ba2", "BB", "Non-investment grade", "#fff2cc"),
    ("BB-", "Ba3", "BB-", "Non-investment grade", "#fff2cc"),
    ("B+", "B1", "B+", "Highly speculative", "#fce5cd"),
    ("B", "B2", "B", "Highly speculative", "#fce5cd"),
    ("B-", "B3", "B-", "Highly speculative", "#fce5cd"),
    ("CCC+", "Caa1", "CCC+", "Substantial credit risk", "#f4cccc"),
    ("CCC", "Caa2", "CCC", "Very high credit risk", "#f4cccc"),
    ("CCC-", "Caa3", "CCC", "Very high credit risk", "#f4cccc"),
    ("CC", "Ca", "CC", "Near default", "#ead1dc"),
    ("C", "C", "C", "Near default / imminent default", "#ead1dc"),
    ("SD", "—", "RD", "Selective / restricted default", "#d9d2e9"),
    ("D", "C", "D", "Default", "#d9d2e9"),
]

st.set_page_config(page_title=C["title"], page_icon="📊", layout="wide", initial_sidebar_state="expanded")

CSS = """<style>
:root{--ink:#0B1F3A;--ink2:#4A6382;--sep:rgba(11,31,58,.12);--accent:#007AFF;--r:10px;
  --font:-apple-system,BlinkMacSystemFont,"SF Pro Text","Helvetica Neue","Segoe UI",Arial,sans-serif}
html,body,.stApp,[data-testid="stAppViewContainer"]{background:#fff;color:var(--ink);font-family:var(--font);
  font-size:14px;-webkit-font-smoothing:antialiased}
/* keep the sidebar toggle available; hide only the deploy / menu chrome */
header[data-testid="stHeader"]{background:transparent}
#MainMenu,footer,.stAppDeployButton,[data-testid="stAppDeployButton"],[data-testid="stMainMenu"]{display:none !important}
.block-container{max-width:1500px;padding:1rem 2rem 2.5rem 2rem !important}
h1,h2,h3,h4{color:var(--ink) !important;font-weight:650;letter-spacing:-.015em}
h3{font-size:1.15rem;margin:1.7rem 0 .55rem 0}
/* sidebar = source list */
[data-testid="stSidebar"]{background:#EEF2F8;border-right:1px solid var(--sep)}
.side-title{font-size:11px;font-weight:700;color:var(--ink2);text-transform:uppercase;letter-spacing:.07em;margin:.4rem 0 .35rem 0}
/* greeting */
.greeting{font-size:30px;font-weight:680;letter-spacing:-.8px;line-height:1.12;color:var(--ink);margin:0 0 .15rem 0}
.greeting-time{font-size:15px;font-weight:550;color:var(--ink2);margin:0 0 .3rem 1px}
.sample-note{font-size:12px;color:var(--ink2);margin:.1rem 0 .6rem 1px}
/* metric groups: flat, hairline */
[data-testid="stMetric"]{background:#F7FAFE;border:1px solid var(--sep);border-radius:var(--r);padding:12px 14px;box-shadow:none}
[data-testid="stMetricLabel"]{color:var(--ink2);font-size:12px;font-weight:600}
[data-testid="stMetricValue"]{color:var(--ink);font-size:25px;font-weight:650;letter-spacing:-.02em}
[data-testid="stMetricDelta"]{font-size:12px}
[data-testid="stPlotlyChart"],[data-testid="stDataFrame"]{border:1px solid var(--sep);border-radius:var(--r);padding:6px;background:#fff}
/* segmented-control tabs */
.stTabs [data-baseweb="tab-list"]{background:#E6ECF5;border-radius:10px;padding:3px;gap:2px;width:fit-content}
.stTabs [data-baseweb="tab"]{border-radius:8px;padding:5px 16px;height:auto;color:var(--ink2);font-weight:550}
.stTabs [aria-selected="true"]{background:#fff;color:var(--ink) !important;box-shadow:0 1px 3px rgba(11,31,58,.18)}
.stTabs [data-baseweb="tab-highlight"],.stTabs [data-baseweb="tab-border"]{display:none}
/* buttons and inputs */
.stButton>button,.stDownloadButton>button,[data-testid="stPopover"]>button{border-radius:7px;min-height:32px;font-weight:500;
  color:var(--ink);background:#fff;border:1px solid rgba(11,31,58,.2);box-shadow:0 .5px 1px rgba(11,31,58,.1)}
.stButton>button[kind="primary"],.stFormSubmitButton>button[kind="primary"]{background:var(--accent);border-color:var(--accent);color:#fff}
[data-baseweb="input"],[data-baseweb="select"]>div{border-radius:7px !important}
:focus-visible{outline:3px solid rgba(0,122,255,.4) !important;outline-offset:1px}
.st-key-acct button{border:0 !important;background:transparent !important;box-shadow:none !important}
.st-key-acct button [data-testid="stIconMaterial"]{color:var(--accent) !important;font-size:30px !important}
/* live status chip */
.live-chip{display:inline-flex;align-items:center;gap:7px;height:26px;padding:0 12px 0 10px;border-radius:999px;font-size:11px;
  font-weight:700;letter-spacing:.08em;background:rgba(11,31,58,.07);color:var(--ink2);border:1px solid rgba(11,31,58,.1)}
.live-chip .dot{width:8px;height:8px;border-radius:50%;background:#8A9BB3}
.live-chip.on{background:rgba(34,166,90,.13);color:#17803f;border-color:rgba(34,166,90,.3)}
.live-chip.on .dot{background:#22A65A;animation:livepulse 1.8s ease-out infinite}
@keyframes livepulse{0%{box-shadow:0 0 0 0 rgba(34,166,90,.55)}70%{box-shadow:0 0 0 7px rgba(34,166,90,0)}100%{box-shadow:0 0 0 0 rgba(34,166,90,0)}}
@media (prefers-reduced-motion:reduce){.live-chip.on .dot{animation:none}}
/* recommendation box */
.independent-judgement{background:#F3F8FF;border:1px solid #CFE2F8;border-left:4px solid var(--accent);border-radius:var(--r);padding:18px 22px;margin:14px 0 8px 0}
.independent-judgement-title{font-size:1.1rem;font-weight:700;color:var(--ink);margin:0 0 8px 0}
.independent-judgement-body{font-size:1rem;line-height:1.6;color:var(--ink)}
.independent-judgement-note{font-size:.85rem;color:var(--ink2);margin-top:10px}
.credit-popover-title{font-size:1.05rem;font-weight:700;color:var(--ink)}
/* login */
.login-heading{font-size:30px;font-weight:720;letter-spacing:-.8px;line-height:1.15;color:var(--ink);margin:0 0 8px 0}
.login-subheading{font-size:16px;font-weight:500;color:var(--ink2);margin:0 0 24px 0}
</style>"""
st.markdown(CSS, unsafe_allow_html=True)


# ------------------------------------------------------------------ small helpers
def clamp(x, lo, hi):
    return max(lo, min(hi, x))


def S_(key, default):
    """Read a widget value from session state, falling back to its default before the widget exists."""
    return st.session_state.get(key, default)


def money(x, c, d=0, signed=False):
    sign = "-" if x < 0 else ("+" if signed else "")
    return f"{sign}{SYM[c]}{abs(x):,.{d}f}"


def rate_fmt(x):
    return f"{x:,.5f}" if x < 1 else f"{x:,.4f}"


def num_fmt(x):
    return "%.6f" if x < 0.01 else ("%.5f" if x < 1 else "%.4f")


def grow(r, t, basis):
    return 1 + r * t if basis == BASIS[0] else (1 + r) ** t


def to_direct(x, conv):
    return x if conv == "Direct" else 1.0 / x


def from_direct(x, conv):
    return x if conv == "Direct" else 1.0 / x


# ------------------------------------------------------------------ market reference data (Frankfurter; daily reference/mid rates)
def _fx_request(base, quote, days=35):
    """Daily reference rates (date, rate) from Frankfurter; no API key. Short timeout so a missing connection never freezes the app."""
    end = dt.date.today()
    start = end - dt.timedelta(days=days)
    params = urllib.parse.urlencode({"base": base, "quotes": quote, "from": start.isoformat(), "to": end.isoformat()})
    req = urllib.request.Request(f"https://api.frankfurter.dev/v2/rates?{params}", headers={"User-Agent": "Model1-TreasuryRisk/1.0"})
    with urllib.request.urlopen(req, timeout=4) as response:
        rows = json.loads(response.read().decode("utf-8"))
    cleaned = sorted((r["date"], float(r["rate"])) for r in rows if r.get("base") == base and r.get("quote") == quote)
    if not cleaned:
        raise ValueError(f"No reference-rate observations returned for {base}/{quote}.")
    return cleaned


@st.cache_data(ttl=900, show_spinner="Loading market data…")
def fetch_major(pairs):
    """Recent series for several pairs, fetched in parallel. Failures are cached as None, so an offline session is not retried on every rerun."""
    def one(p):
        try:
            return p, _fx_request(p[0], p[1], 35)
        except Exception:
            return p, None
    with ThreadPoolExecutor(max_workers=len(pairs)) as ex:
        return dict(ex.map(one, pairs))


@st.cache_data(ttl=900, show_spinner="Loading exchange rates…")
def fetch_rates():
    """Units of each currency per 1 USD: live where available, illustrative otherwise."""
    rates = dict(C["ref_rates_per_usd"])
    live = {}
    others = [c for c in CURRENCIES if c != "USD"]

    def one(c):
        try:
            return c, _fx_request("USD", c, 7)[-1][1]
        except Exception:
            return c, None
    with ThreadPoolExecutor(max_workers=len(others)) as ex:
        for c, r in ex.map(one, others):
            if r:
                rates[c], live[c] = r, True
    return rates, live


def conv(x, a, b):
    """Convert amount x from currency a into currency b."""
    return x * RATES[b] / RATES[a]


def per(home, fc):
    """Units of the home currency per 1 unit of the foreign currency (the direct quote)."""
    return RATES[home] / RATES[fc]


# ------------------------------------------------------------------ sample state (one block per market, in that market's own currency, millions)
def new_state():
    u = random.uniform
    out = {}
    for m, md in C["markets"].items():
        sc, local = md["scale"], md["ccy"]
        cash = u(40, 56) * sc
        hist = [cash]
        for _ in range(7):
            hist.append(max(.3 * sc, hist[-1] - u(-.05, .06) * cash))
        hist.reverse()                                   # 8 weeks of actuals ending at today's balance
        others = [c for c in CURRENCIES if c != local]
        parts = [u(.5, 1.5) for _ in others]
        w0 = u(.5, .7)
        cw = {local: w0}
        cw.update({c: (1 - w0) * p / sum(parts) for c, p in zip(others, parts)})
        out[m] = dict(
            cash=cash, hist=hist, flows=[u(-.035, .045) * cash for _ in range(13)],
            cur=u(1.6, 2.1), hedge=u(55, 75), flt=u(28, 45), rate=random.randint(0, 2), app=u(55, 70), risk=u(35, 62), cw=cw,
            fx=[dict(c=c, h=u(35, 85)) for c in others],
            recs=[dict(Account=a, Matched=round(u(94, 100), 1), Open=random.randint(0, 5)) for a in C["accounts"]],
            debt=[u(4, 9) * sc for _ in range(5)])
    return dict(m=out, stamp=dt.datetime.now())


def drift(S):
    u = random.uniform
    for m, s in S["m"].items():
        sc = C["markets"][m]["scale"]
        s["cash"] = max(.3 * sc, s["cash"] + u(-.6, .7) * sc)
        s["hist"] = s["hist"][1:] + [s["cash"]]
        s["flows"] = [f + u(-.004, .004) * s["cash"] for f in s["flows"]]
        s["cur"] = clamp(s["cur"] + u(-.02, .02), .8, 3.5)
        s["hedge"] = clamp(s["hedge"] + u(-1.5, 1.5), 30, 95)
        s["flt"] = clamp(s["flt"] + u(-.5, .5), 5, 80)
        s["risk"] = clamp(s["risk"] + u(-1.5, 1.5), 20, 95)
        for x in s["fx"]:
            x["h"] = clamp(x["h"] + u(-1.5, 1.5), 20, 95)
        for r in s["recs"]:
            r["Matched"] = round(clamp(r["Matched"] + u(-.2, .2), 90, 100), 1)
        s["debt"] = [max(.1 * sc, v + u(-.2, .2) * sc) for v in s["debt"]]
    S["stamp"] = dt.datetime.now()


def make_view(S, sel, cur):
    """Combine the selected market(s) into one view, converted to the display currency."""
    ms = list(S["m"]) if sel == ALL else [sel]
    k = {m: RATES[cur] / RATES[C["markets"][m]["ccy"]] for m in ms}
    ss = [S["m"][m] for m in ms]
    avg = lambda key: sum(s[key] for s in ss) / len(ss)
    tot = lambda key, i: sum(S["m"][m][key][i] * k[m] for m in ms)
    recs = pd.DataFrame([dict(Account=a,
                              Matched=sum(next(r for r in s["recs"] if r["Account"] == a)["Matched"] for s in ss) / len(ss),
                              Open=sum(next(r for r in s["recs"] if r["Account"] == a)["Open"] for s in ss))
                         for a in C["accounts"]])
    return dict(
        ms=ms, k=k, cash=sum(S["m"][m]["cash"] * k[m] for m in ms),
        hist=[tot("hist", i) for i in range(8)], flows=[tot("flows", i) for i in range(13)], debt=[tot("debt", i) for i in range(5)],
        cur=avg("cur"), hedge=avg("hedge"), flt=avg("flt"), risk=avg("risk"), app=avg("app"),
        rate=max(s["rate"] for s in ss),            # the weakest rating in scope
        fx=[dict(pair=f"{C['markets'][m]['ccy']}/{x['c']}", h=x["h"]) for m in ms for x in S["m"][m]["fx"]],
        recs=recs)


def entities_view(sel, cur):
    rows = []
    for m in (list(C["markets"]) if sel == ALL else [sel]):
        md = C["markets"][m]
        f = RATES[cur] / RATES[md["ccy"]]
        rows += [dict(e, country=m, rev=e["rev"] * f) for e in md["entities"]]
    return rows


def datasets_view(S, sel, cur):
    """Datasets for the selected market(s), with money values converted to the display currency."""
    ms = list(C["markets"]) if sel == ALL else [sel]
    out = {}
    ents = entities_view(sel, cur)
    out[f"Revenue by location, 2024-25 ({cur} 000)"] = dict(
        labels=[e["city"] for e in ents], values=[round(e["rev"] * 1000, 2) for e in ents], unit=f"{cur} 000",
        xt="Location", yt="Revenue", note="Illustrative sample revenue, converted to the display currency.")
    for m in ms:
        md = C["markets"][m]
        f = RATES[cur] / RATES[md["ccy"]]
        tag = f"{m}: " if sel == ALL else ""
        for name, d in md["datasets"].items():
            d = dict(d)
            if d.get("money"):
                d["values"] = [round(v * f, 2) for v in d["values"]]
                d["unit"] = f"{cur} {d['money']}"
                title = f"{tag}{name} ({d['unit']})"
            else:
                title = f"{tag}{name} ({d['unit']})" if d.get("unit") else f"{tag}{name}"
            out[title] = d
        cw = S["m"][m]["cw"]
        out[f"{tag}Cash by currency ({cur} m)"] = dict(
            labels=list(cw), values=[round(S["m"][m]["cash"] * w * f, 2) for w in cw.values()], unit=f"{cur} m",
            xt="Currency held", yt="Cash balance", note="Sample split of cash by currency, in the display currency.")
    return out


# ------------------------------------------------------------------ FX hedge calculations (pure functions; no Streamlit calls)
def fx_defaults(home, fc):
    spot = per(home, fc)
    mid = lambda c: (DEF_RATES[c][0] + DEF_RATES[c][1]) / 200.0
    fwd = spot * (1 + mid(home) * .25) / (1 + mid(fc) * .25)       # interest-rate-parity starting point
    return dict(spot=spot, exp=spot * 1.02, fwd=fwd, fin=fwd, fout=spot * 1.02, strike=spot * 1.01, swap=fwd, prem=spot * .012)


def qkey(name, home, fc, cv):
    return f"{name}_{home}_{fc}_{cv[0]}"


def fx_params():
    """Collect every FX input from session state (defaults before a widget exists) so results never lag a widget."""
    home = DISP
    fcs = [c for c in FC_ORDER if c != home]
    fc = S_(f"fx_fc_{home}", fcs[0])
    if fc not in fcs:
        fc = fcs[0]
    cv = S_("fx_conv", "Direct")
    d = fx_defaults(home, fc)

    def q(name, dv):
        return to_direct(S_(qkey(name, home, fc, cv), from_direct(dv, cv)), cv)
    P = dict(
        home=home, fc=fc, conv=cv, direction=S_("fx_dir", "Payment"), amount=float(S_("fx_amt", 1_000_000.0)),
        months=float(S_("fx_months", 3.0)), basis=S_("fx_basis", BASIS[0]),
        spot=q("fx_spot", d["spot"]), exp=q("fx_exp", d["exp"]), fwd=q("fx_fwd", d["fwd"]),
        fin=q("fx_fin", d["fin"]), fout=q("fx_fout", d["fout"]), strike=q("fx_strike", d["strike"]), swap=q("fx_swap", d["swap"]),
        prem=float(S_(f"fx_prem_{home}_{fc}", d["prem"])), fee=float(S_(f"fx_fee_{home}", 250.0)),
        fsize=float(S_("fx_fsize", 100_000.0)), fcur=S_("fx_fcur", "Foreign"),
        omkt=S_("fx_omkt", "Exchange-traded"), osize=float(S_("fx_osize", 100_000.0)), on=int(S_("fx_on", 10)),
        rates={c: (S_(f"rate_dep_{c}", DEF_RATES[c][0]) / 100.0, S_(f"rate_len_{c}", DEF_RATES[c][1]) / 100.0) for c in (home, fc)})
    P["t"] = P["months"] / 12.0
    P["pay"] = P["direction"] == "Payment"
    return P


ADV = {
    "Forward contract": ("Fixes the rate today for the exact amount and date; no upfront premium.",
                         "Binding, so there is no benefit if the market moves your way; carries counterparty risk."),
    "Currency futures": ("Exchange-traded and transparent, with little counterparty risk; easy to close out.",
                         "Standard sizes and dates leave some exposure unhedged; daily margin calls tie up cash; basis risk."),
    "Currency options": ("Protects against adverse moves while keeping the upside; the premium is the most you can lose.",
                         "The premium is paid up front whether or not the option is used and is expensive in volatile currencies."),
    "Currency swap": ("Suits longer-dated or repeated exposures and can be matched to funding.",
                      "More complex documents, fees and counterparty risk; harder to unwind early."),
    "Money market hedge": ("Uses ordinary deposits and borrowing, so no derivative contract is needed; the rate is certain.",
                           "Needs borrowing capacity and shows on the balance sheet; the gap between deposit and lending rates reduces the result."),
}


def hedge_results(P):
    home, fc, a, t, pay, basis = P["home"], P["fc"], P["amount"], P["t"], P["pay"], P["basis"]
    spot, exp = P["spot"], P["exp"]
    h_dep, h_len = P["rates"][home]
    f_dep, f_len = P["rates"][fc]
    unhedged = a * exp
    verb = "pay" if pay else "receive"
    noun = "cost" if pay else "proceeds"
    mths = f"{P['months']:g}"

    def pack(name, kind, out, ref, steps, extra=None):
        pct = (ref / spot - 1) * 100
        return dict(name=name, kind=kind, outcome=out, eff=out / a if a else 0.0, ref=ref, pct=pct,
                    ann=(pct / t if t > 0 else 0.0), gain=(unhedged - out) if pay else (out - unhedged),
                    steps=steps, extra=extra or [], adv=ADV[name][0], dis=ADV[name][1])
    res = []

    # 1. forward
    fwd = P["fwd"]
    out = a * fwd
    fair = spot * grow((h_dep + h_len) / 2, t, basis) / grow((f_dep + f_len) / 2, t, basis)
    dev = (fwd / fair - 1) * 100
    res.append(pack("Forward contract", "Forward rate", out, fwd, [
        f"Agree today to {verb} {a:,.0f} {fc} in {mths} months at a fixed {fwd:.4f} {home} per {fc}.",
        f"{noun.capitalize()} = {a:,.0f} × {fwd:.4f} = {money(out, home)}.",
        f"Interest-rate parity (mid of deposit and lending rates) implies about {fair:.4f}; the quoted forward is {abs(dev):.2f}% {'above' if dev > 0 else 'below'} that."]))

    # 2. futures: the model works out the number of contracts from the amount to hedge and the futures price
    fin, fout, size = P["fin"], P["fout"], P["fsize"]
    home_sized = P["fcur"] == "Home"
    # contract size in home currency: exposure in home currency at the entry futures price; in foreign currency: exposure directly
    exact = (a * fin / size) if home_sized else (a / size)
    nc = int(math.floor(exact + 0.5))                    # rounded to the nearest whole contract
    if home_sized:
        hedged_fc = nc * size / fin                      # foreign amount covered at the entry futures price
        # price quoted as foreign per 1 home: p = 1 / direct price; the gain is earned in foreign currency, then converted at the expected spot
        p_in, p_out = 1.0 / fin, 1.0 / fout
        gain_fc = (p_in - p_out if pay else p_out - p_in) * nc * size
        pnl = gain_fc * exp
        out = (a - gain_fc) * exp if pay else (a + gain_fc) * exp
    else:
        hedged_fc = nc * size
        pnl_long = (fout - fin) * hedged_fc
        pnl = pnl_long if pay else -pnl_long
        out = unhedged - pnl if pay else unhedged + pnl
    cover = hedged_fc / a if a else 0.0
    diff_c = nc - exact                                  # contracts over (+) or under (-) the exact requirement
    diff_fc = hedged_fc - a
    status = "Fully hedged" if abs(cover - 1) < 1e-9 else ("Over-hedged" if cover > 1 else "Under-hedged")
    # hedge efficiency = futures gain (loss) / loss (gain) on the underlying exposure
    under = (a * spot - unhedged) if pay else (unhedged - a * spot)     # underlying result versus today's spot (gain +, loss -)
    eff_pct = (-pnl / under * 100) if abs(under) > 1e-9 else None
    res.append(pack("Currency futures", "Futures price", out, fin, [
        f"Exposure to hedge: {a:,.0f} {fc}. Contract size {size:,.0f} {home if home_sized else fc}; entry futures price {fin:.4f}.",
        (f"Contracts = ({a:,.0f} {fc} × {fin:.4f}) ÷ {size:,.0f} {home} = {exact:,.2f}, rounded to {nc} contracts." if home_sized
         else f"Contracts = {a:,.0f} ÷ {size:,.0f} {fc} = {exact:,.2f}, rounded to {nc} contracts."),
        f"{('Sell' if pay else 'Buy') if home_sized else ('Buy' if pay else 'Sell')} {nc} {'%s ' % home if home_sized else '%s ' % fc}futures contracts, covering {hedged_fc:,.0f} {fc} ({cover:.2%} of the exposure): {status.lower()}.",
        f"Close out at {fout:.4f}: the futures {'gain' if pnl >= 0 else 'loss'} is {money(abs(pnl), home)}.",
        f"The underlying {'purchase' if pay else 'sale'} happens at the expected spot of {exp:.4f}: {money(unhedged, home)}.",
        f"Net {noun} after the futures result = {money(out, home)}.",
        (f"Hedge efficiency = futures {'gain' if pnl >= 0 else 'loss'} {money(abs(pnl), home)} ÷ underlying {'loss' if under < 0 else 'gain'} {money(abs(under), home)} = {eff_pct:.1f}%."
         if eff_pct is not None else "Hedge efficiency is not defined because the underlying exposure has no gain or loss between today's spot and the expected spot.")],
        [f"Basis at entry (futures minus spot) is {fin - spot:+.5f}; basis risk remains if futures and spot do not converge."]))
    res[-1]["fut"] = dict(exact=exact, n=nc, diff_c=diff_c, diff_fc=diff_fc, cover=cover, status=status,
                          pnl=pnl, under=under, eff=eff_pct, hedged_fc=hedged_fc, home_sized=home_sized)

    # 3. options
    otc = P["omkt"] == "OTC"
    n = a if otc else P["on"] * P["osize"]
    covered = min(n, a)
    k_, p_ = P["strike"], P["prem"]
    prem_fv = n * p_ * grow(h_len, t, basis)
    if pay:
        exercised = exp > k_
        out = covered * min(exp, k_) + (a - covered) * exp + prem_fv
    else:
        exercised = exp < k_
        out = covered * max(exp, k_) + (a - covered) * exp - prem_fv
    res.append(pack("Currency options", "Strike", out, k_, [
        f"{'Buy' if pay else 'Sell'} a {'tailor-made OTC' if otc else 'set of exchange-traded'} {'call' if pay else 'put'} option on {n:,.0f} {fc} with strike {k_:.4f} ({covered / a:.0%} of the exposure).",
        f"Premium {p_:.5f} {home} per {fc} × {n:,.0f} = {money(n * p_, home)} today; carried to maturity at the {home} lending rate = {money(prem_fv, home)}.",
        f"At the expected spot of {exp:.4f} the option is {'in' if exercised else 'out of'} the money, so you {'exercise at the strike' if exercised else 'let it lapse and deal at spot'}.",
        f"Net {noun} including the premium = {money(out, home)}."],
        [f"The strike is {abs(k_ / spot - 1) * 100:.2f}% {'above' if k_ > spot else 'below'} spot; the premium is the most you can lose on the option itself."]))

    # 4. swap (simplified: principal exchanged at the swap rate, fee included)
    sr, fee = P["swap"], P["fee"]
    out = a * sr + fee if pay else a * sr - fee
    res.append(pack("Currency swap", "Swap rate", out, sr, [
        f"Exchange principal at the agreed swap rate of {sr:.4f} {home} per {fc} for {mths} months.",
        f"{a:,.0f} × {sr:.4f} {'+' if pay else '−'} fee {money(fee, home)} = {money(out, home)}.",
        "Simplified: coupon legs and credit spreads are not priced, so treat this as a principal-only swap."]))

    # 5. money market hedge: uses the deposit and lending rates the user entered
    if pay:
        pv_f = a / grow(f_dep, t, basis)
        pv_h = pv_f * spot
        out = pv_h * grow(h_len, t, basis)
        steps = [f"Deposit {pv_f:,.0f} {fc} today at the {fc} deposit rate of {f_dep * 100:.2f}% so it grows to {a:,.0f} {fc} by the payment date.",
                 f"Buy {pv_f:,.0f} {fc} at today's spot of {spot:.4f} = {money(pv_h, home)}, funded by borrowing {home} at the lending rate of {h_len * 100:.2f}%.",
                 f"Repay the {home} loan with interest at maturity = {money(out, home)}."]
    else:
        pv_f = a / grow(f_len, t, basis)
        pv_h = pv_f * spot
        out = pv_h * grow(h_dep, t, basis)
        steps = [f"Borrow {pv_f:,.0f} {fc} today at the {fc} lending rate of {f_len * 100:.2f}%; the loan grows to {a:,.0f} {fc}, repaid from the receipt.",
                 f"Convert at today's spot of {spot:.4f} = {money(pv_h, home)} and deposit it at the {home} deposit rate of {h_dep * 100:.2f}%.",
                 f"The deposit grows to {money(out, home)} by the receipt date."]
    res.append(pack("Money market hedge", "Implied rate", out, out / a if a else spot, steps,
                    [f"Uses the {'lending rate for ' + home if pay else 'lending rate for ' + fc} and the {'deposit rate for ' + fc if pay else 'deposit rate for ' + home}; the spread between deposit and lending rates is a real cost."]))
    return res, dict(outcome=unhedged, rate=exp, pct=(exp / spot - 1) * 100)


def gl_label(g):
    return "Break-even" if abs(g) < 0.5 else ("Surplus" if g > 0 else "Deficit")


def pd_text(pct):
    if abs(pct) < 0.005:
        return "At spot"
    return f"{pct:+.2f}% {'premium' if pct > 0 else 'discount'}"


def judgement(P, RES, UNH):
    home, fc, pay = P["home"], P["fc"], P["pay"]
    best = max(RES, key=lambda r: r["gain"])
    worst = min(RES, key=lambda r: r["gain"])
    noun = "cost" if pay else "receipt"
    s1 = (f"On the assumptions entered, the {best['name'].lower()} gives the best result: a net {noun} of {money(best['outcome'], home)} for "
          f"{fc} {P['amount']:,.0f}, which is a {gl_label(best['gain']).lower()} of {money(abs(best['gain']), home)} against leaving the exposure unhedged at the expected spot of {P['exp']:.4f}.")
    s2 = (f"The {worst['name'].lower()} ranks last, with a {gl_label(worst['gain']).lower()} of {money(abs(worst['gain']), home)}."
          if worst is not best else "")
    s3 = f"The {best['kind'].lower()} used by the leading instrument is at a {pd_text(best['pct'])} to spot."
    s4 = ("A deficit against the unhedged case is the price of certainty, and the ranking would change if the spot rate ends up "
          "different from the expected rate entered.")
    return " ".join(x for x in (s1, s2, s3, s4) if x)


# ------------------------------------------------------------------ chart styling (every chart except the map)
def fig_style(fig, h=320):
    fig.update_layout(
        template="plotly_white", height=h, margin=dict(l=10, r=10, t=58, b=10), colorway=PAL,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", uirevision="treasury-risk-model",
        font=dict(family=FONT, size=13, color=NAVY),
        title=dict(font=dict(size=15, color=NAVY), x=0.01, xanchor="left"),
        hoverlabel=dict(bgcolor="white", font_size=12, font_color=NAVY))
    ax = dict(title_font=dict(size=13, color=NAVY), tickfont=dict(size=12, color=NAVY), linecolor=NAVY, linewidth=1,
              ticks="outside", tickcolor=NAVY, zeroline=False)
    fig.update_xaxes(showgrid=False, **ax)
    fig.update_yaxes(showgrid=True, gridcolor=GRID, **ax)
    return fig


def axes(fig, x=None, y=None):
    if x:
        fig.update_xaxes(title_text=f"<b>{x}</b>")
    if y:
        fig.update_yaxes(title_text=f"<b>{y}</b>")
    return fig


def is_time_series(labels):
    return len(labels) > 0 and pd.to_datetime(pd.Series(labels), format="%b %Y", errors="coerce").notna().all()


def make_chart(kind, d, title):
    df = pd.DataFrame({"label": [str(x) for x in d["labels"]], "value": d["values"]})
    unit = d.get("unit", "")
    xt, yt = d.get("xt", "Category"), d.get("yt", "Value")
    ylab = f"{yt} ({unit})" if unit else yt
    ts = is_time_series(df["label"])
    if kind == "Pie" and (ts or len(df) > 6 or (df["value"] < 0).any()):
        kind = "Line" if ts else "Horizontal bar"        # pies only for a few positive parts
    if kind == "Area":
        kind = "Line"
    if kind in ("Bar", "Horizontal bar") and not ts:
        df = df.sort_values("value", ascending=(kind == "Horizontal bar"))
    top = df.loc[df["value"].idxmax()]
    low = df.loc[df["value"].idxmin()]
    if kind == "Pie":
        fig = px.pie(df, names="label", values="value")
        fig.update_traces(textinfo="label+percent", textposition="outside")
        fig.update_layout(title=f"{title}: {top['label']} is the largest share ({top['value'] / df['value'].sum():.0%})")
        return fig_style(fig, 380)
    if kind == "Horizontal bar":
        fig = px.bar(df, x="value", y="label", orientation="h", text="value")
        fig.add_vline(x=float(df["value"].mean()), line_dash="dot", line_color=ORANGE, annotation_text="Average", annotation_font_color=NAVY)
        fig.update_traces(marker_color=BLUE, texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False)
        axes(fig, ylab, xt)
    elif kind == "Line":
        fig = px.line(df, x="label", y="value", markers=True)
        fig.update_traces(line_color=BLUE, line_width=3, marker_color=BLUE)
        for row, txt, ay in ((top, "Peak", -30), (low, "Low", 30)):
            fig.add_annotation(x=row["label"], y=row["value"], text=f"{txt} {row['value']:,.0f}", showarrow=True, ay=ay,
                               font=dict(color=NAVY, size=12), arrowcolor=NAVY)
        fig.update_xaxes(nticks=12)
        axes(fig, xt, ylab)
    else:
        fig = px.bar(df, x="label", y="value", text="value")
        fig.add_hline(y=float(df["value"].mean()), line_dash="dot", line_color=ORANGE, annotation_text="Average", annotation_font_color=NAVY)
        fig.update_traces(marker_color=BLUE, texttemplate="%{text:,.0f}", textposition="outside", cliponaxis=False)
        axes(fig, xt, ylab)
    fig.update_layout(title=f"{title}: highest {top['label']} ({top['value']:,.0f}), lowest {low['label']} ({low['value']:,.0f})")
    return fig_style(fig, 380)


# ------------------------------------------------------------------ login
import html as _html


def esc(s):
    """Stop '$' (the US dollar symbol) from being read as LaTeX by Streamlit's markdown."""
    return str(s).replace("$", "\\$")


def esc_html(s):
    return _html.escape(str(s)).replace("$", "&#36;")


# Public demonstration sign-in: the visitor types any username they like. No password, no secrets file.
# This is a session greeting only, NOT identity verification or access security.
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "current_username" not in st.session_state:
    st.session_state["current_username"] = ""

if not st.session_state["authenticated"]:
    st.markdown("<style>[data-testid='stSidebar'],[data-testid='collapsedControl'],[data-testid='stSidebarCollapsedControl']{display:none}</style>",
                unsafe_allow_html=True)
    st.markdown("""<div style='max-width:560px;margin:9vh auto 0 auto;text-align:center;'>
      <div class='login-heading'>Welcome</div>
      <div class='login-subheading'>Sign in to the Treasury &amp; Financial Risk Model</div>
    </div>""", unsafe_allow_html=True)
    _, login_col, _ = st.columns([1, 1.1, 1])
    with login_col:
        with st.form("model1_login_form", clear_on_submit=False):
            entered_username = st.text_input("Username", placeholder="Enter your desired username", max_chars=40)
            submitted = st.form_submit_button("Sign in", use_container_width=True, type="primary")
        if submitted:
            clean_username = " ".join(entered_username.split())
            if clean_username:
                st.session_state["authenticated"] = True
                st.session_state["current_username"] = clean_username
                st.rerun()
            else:
                st.error("Please enter a username to continue.")
    st.stop()

# ------------------------------------------------------------------ session, rates and market / currency selection
RATES, LIVE_RATES = fetch_rates()
if "S" not in st.session_state:
    st.session_state["S"] = new_state()
S = st.session_state["S"]

st.session_state.setdefault("market", C["home_market"])
st.session_state.setdefault("disp_ccy", C["markets"][C["home_market"]]["ccy"])


def _sync_ccy():
    m = st.session_state["market"]
    st.session_state["disp_ccy"] = C["markets"][m]["ccy"] if m != ALL else C["markets"][C["home_market"]]["ccy"]


with st.sidebar:
    st.markdown("<div class='side-title'>Market &amp; currency</div>", unsafe_allow_html=True)
    st.selectbox("Market (location)", [ALL] + list(C["markets"]), key="market", on_change=_sync_ccy,
                 help="Choose the country you want to analyse. Every tab, including the map, follows this choice.")
    st.selectbox("Display currency", CURRENCIES, key="disp_ccy", format_func=lambda c: f"{c} ({SYM[c]})",
                 help="Amounts are converted into this currency. It is also the home currency in the foreign currency risk tab.")
    live_all = all(LIVE_RATES.get(c) for c in CURRENCIES if c != "USD")
    st.caption(("Conversion rates: live Frankfurter reference rates." if live_all else
                "Conversion rates: illustrative (live rates unavailable for at least one currency)."))
    st.caption("1 USD = " + " · ".join(f"{RATES[c]:,.2f} {c}" for c in CURRENCIES if c != "USD"))
    if st.button("Refresh rates", key="refresh_rates", use_container_width=True):
        st.cache_data.clear()
        st.rerun()
    st.markdown("<div class='side-title' style='margin-top:1.2rem'>Cash forecast assumptions</div>", unsafe_allow_html=True)
    st.number_input("Scenario spread (± % of cash per √week)", min_value=0.5, max_value=15.0, value=4.0, step=0.5, key="spread",
                    help="Best and worst cases sit this far above and below the expected line, widening each week.")
    st.number_input("Minimum liquidity (% of today's cash)", min_value=10, max_value=100, value=70, step=5, key="floor",
                    help="The policy floor drawn on the cash forecast.")

SEL = st.session_state["market"]
DISP = st.session_state["disp_ccy"]
CCY = SYM[DISP]
LABEL = "All markets" if SEL == ALL else SEL

# FX inputs and results are computed here, before any tab is drawn, so the Overview never shows stale hedge results.
P = fx_params()
RES, UNH = hedge_results(P)

# ------------------------------------------------------------------ top bar
active_username = st.session_state.get("current_username", "")
left, live_col, refresh_col, credit_col, profile_col = st.columns([6.0, 2.1, 1.6, 1.6, 0.5], vertical_alignment="center")
with left:
    st.markdown(f"<div class='greeting'>Hi {_html.escape(active_username)}</div>", unsafe_allow_html=True)

    @st.fragment(run_every=60)
    def greeting_clock():
        now_display = dt.datetime.now(TZ) if TZ else dt.datetime.now().astimezone()
        st.markdown(f"<div class='greeting-time'>{now_display:%A, %d %B} · {now_display:%H:%M}</div>", unsafe_allow_html=True)
    greeting_clock()
with live_col:
    lc1, lc2 = st.columns([1, 2.4], vertical_alignment="center")
    lc1.toggle("Live", key="live", label_visibility="collapsed", help="Update the sample data every 5 seconds")
    _on = bool(st.session_state.get("live", False))
    lc2.markdown(f"<div class='live-chip {'on' if _on else 'off'}'><span class='dot'></span>{'LIVE' if _on else 'PAUSED'}</div>",
                 unsafe_allow_html=True)
with refresh_col:
    if st.button("↻ Regenerate", help="Generate a fresh set of illustrative sample values", key="dashboard_refresh", use_container_width=True):
        st.session_state["S"] = new_state()
        st.rerun()
with credit_col:
    with st.popover("Credit rating scale", use_container_width=True):
        st.markdown("<div class='credit-popover-title'>Credit rating scale</div>", unsafe_allow_html=True)
        rdf = pd.DataFrame([r[:4] for r in RT], columns=["S&P", "Moody's", "Fitch", "Credit quality"])
        colours = [r[4] for r in RT]
        st.dataframe(rdf.style.apply(lambda col: [f"background-color:{colours[i]};color:#172b40" if col.name == "Credit quality" else "" for i in range(len(col))]),
                     hide_index=True, height=620, use_container_width=True)
with profile_col:
    with st.container(key="acct"):
        with st.popover(" ", icon=":material/account_circle:", help="Current user and account options"):
            st.markdown("**Currently logged in**")
            st.write(f"👤 {esc(active_username)}")
            st.caption("Active session")
            if st.button("Log out", key="profile_logout", use_container_width=True):
                st.session_state.clear()
                st.rerun()
st.markdown("<div class='sample-note'>Illustrative sample data for demonstration. Market rates come from Frankfurter where available.</div>",
            unsafe_allow_html=True)

LIVE = bool(st.session_state.get("live", False))
tabs = dict(zip(C["tabs"], st.tabs([NAMES[t] for t in C["tabs"]])))


# ------------------------------------------------------------------ overview charts
def cash_fan(V, spread, floor_pct, cur):
    sym = SYM[cur]
    hist, c0, flows = V["hist"], V["cash"], V["flows"]
    exp = [c0]
    for f in flows:
        exp.append(exp[-1] + f)                                         # weeks 0..13
    band = [c0 * spread / 100.0 * math.sqrt(w) for w in range(14)]        # widens each week, zero today
    best = [e + b for e, b in zip(exp, band)]
    worst = [e - b for e, b in zip(exp, band)]
    floor = c0 * floor_pct / 100.0
    xh, xf = list(range(-7, 1)), list(range(0, 14))
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=xh, y=hist, mode="lines+markers", name="Actual", line=dict(color=NAVY, width=3), marker=dict(size=5),
                             hovertemplate=f"Week %{{x}}: {sym}%{{y:,.1f}}m<extra>Actual</extra>"))
    for name, ys, col in (("Best case", best, GREEN), ("Expected", exp, BLUE), ("Worst case", worst, RED)):
        fig.add_trace(go.Scatter(x=xf, y=ys, mode="lines", name=name, line=dict(color=col, width=3),
                                 hovertemplate=f"Week %{{x}}: {sym}%{{y:,.1f}}m<extra>{name}</extra>"))
        fig.add_annotation(x=13, y=ys[-1], text=f"<b>{name} {sym}{ys[-1]:,.1f}m</b>", showarrow=False, xanchor="left", xshift=8,
                           font=dict(color=col, size=12))
    fig.add_vline(x=0, line_dash="dot", line_color=NAVY, annotation_text="Today", annotation_position="top", annotation_font_color=NAVY)
    fig.add_hline(y=floor, line_dash="dot", line_color=ORANGE, annotation_text=f"Minimum liquidity {sym}{floor:,.1f}m",
                  annotation_position="bottom left", annotation_font_color=NAVY)
    breach = next((w for w in range(1, 14) if worst[w] < floor), None)
    title = (f"Worst case falls below the {sym}{floor:,.1f}m minimum in week {breach}" if breach
             else f"Cash stays above the {sym}{floor:,.1f}m minimum in every scenario (worst-case low {sym}{min(worst):,.1f}m)")
    fig.update_layout(title=title, showlegend=False)
    fig.update_xaxes(tickmode="array", tickvals=list(range(-7, 14)), ticktext=["Today" if w == 0 else f"{w:+d}" for w in range(-7, 14)], range=[-7.6, 17.5])
    axes(fig, "Weeks from today (negative = past)", f"Cash balance ({cur} m)")
    return fig_style(fig, 420)


def hedge_ratio_chart(V):
    df = pd.DataFrame(V["fx"]).sort_values("h")
    ok = df["h"].between(60, 80)
    fig = go.Figure(go.Bar(x=df["h"], y=df["pair"], orientation="h", marker_color=[GREEN if v else ORANGE for v in ok],
                           text=[f"{v:.0f}%" for v in df["h"]], textposition="outside", cliponaxis=False))
    fig.add_vrect(x0=60, x1=80, fillcolor=GREEN, opacity=.10, line_width=0, layer="below", annotation_text="Policy 60-80%",
                  annotation_position="top left", annotation_font_color=NAVY)
    fig.update_xaxes(range=[0, 105])
    fig.update_layout(title=f"{int((~ok).sum())} of {len(df)} currency pairs are outside the hedge policy")
    axes(fig, "Share of exposure hedged (%)", "Currency pair (home/foreign)")
    return fig_style(fig, max(300, 46 * len(df) + 130))


def risk_chart(V):
    over = V["risk"] > V["app"]
    fig = go.Figure(go.Bar(x=[V["risk"]], y=["Total risk"], orientation="h", width=.42, marker_color=RED if over else GREEN,
                           text=[f"{V['risk']:.0f}%"], textposition="inside", insidetextanchor="middle", textfont=dict(color="white", size=15)))
    fig.add_vline(x=V["app"], line_color=NAVY, line_width=3, annotation_text=f"Appetite {V['app']:.0f}%", annotation_position="top",
                  annotation_font_color=NAVY)
    fig.update_xaxes(range=[0, 100])
    fig.update_layout(title=f"Risk is {abs(V['risk'] - V['app']):.0f} points {'above' if over else 'below'} the approved appetite")
    axes(fig, "Risk exposure (% of approved limit)", "Measure")
    return fig_style(fig, 300)


def debt_chart(V, cur):
    sym, v = SYM[cur], V["debt"]
    labels = ["Under 1 year", "1-2 years", "2-3 years", "3-5 years", "Over 5 years"]
    fig = go.Figure(go.Bar(x=labels, y=v, marker_color=[ORANGE] + [BLUE] * 4, text=[f"{sym}{x:,.1f}m" for x in v],
                           textposition="outside", cliponaxis=False))
    fig.update_layout(title=f"{v[0] / sum(v):.0%} of debt ({sym}{v[0]:,.1f}m) matures within a year")
    axes(fig, "Time to maturity", f"Debt outstanding ({cur} m)")
    return fig_style(fig, 340)


# ------------------------------------------------------------------ overview
def overview():
    if LIVE and (dt.datetime.now() - S["stamp"]).total_seconds() >= 4.5:
        drift(S)
    V = make_view(S, SEL, DISP)
    st.subheader(f"{LABEL} overview")
    st.caption(f"Figures in {DISP} ({CCY}){' — all four markets consolidated at the sidebar rates' if SEL == ALL else ''} · sample data updated {S['stamp']:%H:%M:%S}{' · live' if LIVE else ''}")

    rt = 7 + V["rate"]
    head = 9 - rt
    prev = V["hist"][-2]
    recs_df = V["recs"]
    k1, k2, k3, k4, k5, k6 = st.columns(6)
    k1.metric("Cash & equivalents", f"{CCY}{V['cash']:,.1f}m", f"{(V['cash'] - prev) / prev * 100:+.1f}% week on week")
    k2.metric("Current ratio", f"{V['cur']:.2f}x", f"{'Above' if V['cur'] >= 1.5 else 'Below'} 1.5x target", delta_color="off")
    k3.metric("FX hedge ratio", f"{V['hedge']:.0f}%",
              "In policy" if 60 <= V["hedge"] <= 80 else ("Above policy" if V["hedge"] > 80 else "Below policy"), delta_color="off",
              help="Policy range is 60-80% of FX exposure hedged.")
    k4.metric("Floating-rate debt", f"{V['flt']:.0f}%", "Moderate" if V["flt"] < 40 else "Consider a swap or FRA", delta_color="off")
    k5.metric("Credit rating (sample)", RT[rt][0], f"{head} notch(es) above sub-IG" if head else "At the investment-grade floor", delta_color="off",
              help=RT[rt][3])
    k6.metric("Bank recs matched", f"{recs_df['Matched'].mean():.1f}%", f"{int(recs_df['Open'].sum())} open items", delta_color="off")

    st.markdown("### Liquidity")
    st.plotly_chart(cash_fan(V, float(S_("spread", 4.0)), float(S_("floor", 70)), DISP), use_container_width=True, key="cash_fan")
    st.markdown("### Risk position")
    a, b, c = st.columns(3)
    a.plotly_chart(hedge_ratio_chart(V), use_container_width=True, key="hedge_ratio")
    b.plotly_chart(debt_chart(V, DISP), use_container_width=True, key="debt_chart")
    c.plotly_chart(risk_chart(V), use_container_width=True, key="risk_chart")

    st.markdown("### Entities and reconciliations")
    t1, t2 = st.columns([3, 2])
    ents = pd.DataFrame(entities_view(SEL, DISP))
    ents["Share"] = ents["rev"] / ents["rev"].sum() * 100
    ents = ents.sort_values("rev", ascending=False)[["name", "country", "rev", "Share"]]
    t1.dataframe(ents, hide_index=True, use_container_width=True, column_config={
        "name": "Entity", "country": "Country",
        "rev": st.column_config.NumberColumn(f"Revenue ({DISP} m)", format=f"{CCY}%.2fm"),
        "Share": st.column_config.ProgressColumn("Share of revenue (%)", format="%.1f", min_value=0, max_value=float(ents["Share"].max()))})
    t2.dataframe(recs_df, hide_index=True, use_container_width=True, column_config={
        "Matched": st.column_config.ProgressColumn("Matched (%)", format="%.1f", min_value=90, max_value=100),
        "Open": st.column_config.NumberColumn("Open items", format="%d")})

    # ----- hedge results (computed above from the Foreign Currency Risk inputs)
    home, fc, pay = P["home"], P["fc"], P["pay"]
    st.markdown("### Hedge comparison")
    st.caption(esc(f"{'Payment' if pay else 'Receipt'} of {fc} {P['amount']:,.0f} in {P['months']:g} months · home currency {home} · spot {rate_fmt(P['spot'])} · expected spot {rate_fmt(P['exp'])}"))
    rows = [dict(Instrument="Unhedged (benchmark)", **{"Rate achieved": rate_fmt(UNH["rate"]), "Premium / discount to spot": pd_text(UNH["pct"]),
                                                       f"Net {'cost' if pay else 'proceeds'} ({home})": money(UNH["outcome"], home), "Surplus / deficit vs unhedged": "—"})]
    for r in RES:
        rows.append({"Instrument": r["name"], "Rate achieved": rate_fmt(r["eff"]), "Premium / discount to spot": f"{r['kind']}: {pd_text(r['pct'])}",
                     f"Net {'cost' if pay else 'proceeds'} ({home})": money(r["outcome"], home),
                     "Surplus / deficit vs unhedged": f"{money(r['gain'], home, signed=True)} {gl_label(r['gain']).lower()}"})
    st.dataframe(pd.DataFrame(rows), hide_index=True, use_container_width=True)

    st.markdown("### Instrument trade-offs")
    st.table(pd.DataFrame([dict(Instrument=n, Advantages=ADV[n][0], Disadvantages=ADV[n][1]) for n in INSTRUMENTS]).set_index("Instrument"))
    st.markdown(f"<div class='independent-judgement'><div class='independent-judgement-title'>Recommendation</div>"
                f"<div class='independent-judgement-body'>{esc_html(judgement(P, RES, UNH))}</div>"
                f"<div class='independent-judgement-note'>Indicative only. Subject to review and validation before any decision.</div></div>",
                unsafe_allow_html=True)
    st.caption(C["footer"])


with tabs["overview"]:
    st.fragment(run_every=5 if LIVE else None)(overview)()


# ------------------------------------------------------------------ foreign currency risk
def qinput(col, label, name, dv, help=None):
    """Rate input in the chosen quotation convention; the key carries pair and convention so each has its own value."""
    v = float(from_direct(dv, P["conv"]))
    step = 10.0 ** (math.floor(math.log10(v)) - 3) if v > 0 else 0.0001
    return col.number_input(label, min_value=1e-6, value=v, step=step, format=num_fmt(v),
                            key=qkey(name, P["home"], P["fc"], P["conv"]), help=help)


def show_result(r):
    home, noun = P["home"], ("cost" if P["pay"] else "proceeds")
    m1, m2, m3 = st.columns(3)
    m1.metric(f"Net {noun} ({home})", money(r["outcome"], home), help=esc(f"Effective rate {rate_fmt(r['eff'])} {home} per {P['fc']}"))
    m2.metric(f"{r['kind']} vs spot", pd_text(r["pct"]), f"{r['ann']:+.2f}% a year", delta_color="off",
              help="A premium means the rate is above spot; a discount means it is below spot (home currency per 1 foreign unit).")
    m3.metric("Versus unhedged", gl_label(r["gain"]), money(r["gain"], home, signed=True) if abs(r["gain"]) >= .5 else None, delta_color="normal",
              help="Surplus: this hedge leaves you better off than not hedging at the expected spot. Deficit: worse off.")
    with st.expander("Show workings"):
        for s_ in r["steps"] + r["extra"]:
            st.markdown("- " + esc(s_))


with tabs["fx"]:
    home, fc = P["home"], P["fc"]
    fcs = [c for c in FC_ORDER if c != home]
    direct = P["conv"] == "Direct"
    qlab = f"({home} per 1 {fc})" if direct else f"({fc} per 1 {home})"
    st.subheader("Foreign Currency Risk")
    st.caption(f"Home currency: {home} ({SYM[home]}). Change the market or display currency in the sidebar to change the home currency and the foreign currencies on offer.")

    st.markdown("### Market data")
    pairs = (("USD", "ZAR"), ("GBP", "USD"), ("USD", "BWP"), ("GBP", "ZAR"))
    major = fetch_major(pairs)
    for col, (b_, q_) in zip(st.columns(4), pairs):
        s_ = major.get((b_, q_))
        if s_:
            chg = (s_[-1][1] / s_[0][1] - 1) * 100 if s_[0][1] else 0
            col.metric(f"{b_}/{q_}", f"{s_[-1][1]:,.4f}", f"{chg:+.2f}% over 35 days", delta_color="off")
            col.caption(f"Rate date {s_[-1][0]}")
        else:
            col.metric(f"{b_}/{q_}", "—")
            col.caption("Not available right now")
    st.caption("Frankfurter daily reference (mid) rates, not executable bid/offer or intraday prices.")
    with st.expander("Spot-rate lookup"):
        lk = ["BWP", "ZAR", "GBP", "USD", "EUR", "JPY", "CHF", "CNY", "AUD", "CAD"]
        st.session_state.setdefault("lk_base", "USD")
        st.session_state.setdefault("lk_quote", "BWP")
        l1, l2, l3 = st.columns([1, 1, 1], vertical_alignment="bottom")
        lb = l1.selectbox("From", lk, key="lk_base")
        lq = l2.selectbox("To", lk, key="lk_quote")
        if l3.button("Get latest rate", key="lk_go", use_container_width=True):
            st.session_state.pop("lk_result", None)
            if lb == lq:
                st.session_state["lk_result"] = dict(error="Choose two different currencies.")
            else:
                try:
                    ser = _fx_request(lb, lq, 10)
                    st.session_state["lk_result"] = dict(pair=(lb, lq), date=ser[-1][0], rate=ser[-1][1])
                except Exception:
                    st.session_state["lk_result"] = dict(error=f"No rate is available for {lb}/{lq} right now (offline or not published).")
        res_ = st.session_state.get("lk_result")
        if res_ and res_.get("error"):
            st.warning(res_["error"])
        elif res_ and res_.get("pair") == (lb, lq):
            st.metric(f"{lb}/{lq}", f"{res_['rate']:,.5f}", f"Reference rate dated {res_['date']}", delta_color="off")

    st.markdown("### Exposure")
    r1 = st.columns(4)
    r1[0].selectbox("Direction", ["Payment", "Receipt"], key="fx_dir", help="Payment: you must pay foreign currency. Receipt: you will receive it.")
    r1[1].selectbox("Foreign currency", fcs, key=f"fx_fc_{home}")
    r1[2].number_input(f"Amount ({fc})", min_value=1.0, value=1_000_000.0, step=10_000.0, format="%.0f", key="fx_amt")
    r1[3].selectbox("Quotation", ["Direct", "Indirect"], key="fx_conv",
                    format_func=lambda x: f"Direct ({home} per 1 {fc})" if x == "Direct" else f"Indirect ({fc} per 1 {home})",
                    help="Changing the quotation resets the rate inputs to fresh defaults.")
    d_ = fx_defaults(home, fc)
    r2 = st.columns(3)
    qinput(r2[0], f"Spot rate {qlab}", "fx_spot", d_["spot"])
    qinput(r2[1], f"Expected spot at payment date {qlab}", "fx_exp", d_["exp"], help="Your forecast of the spot rate when the cash flow happens. It drives the unhedged benchmark.")
    r2[2].number_input("Expected payment period (months)", min_value=0.5, max_value=60.0, value=3.0, step=0.5, key="fx_months")
    st.markdown("**Interest rates (% a year)**")
    r3 = st.columns(5)
    for col, c, i, word in ((r3[0], home, 0, "deposit"), (r3[1], home, 1, "lending"), (r3[2], fc, 0, "deposit"), (r3[3], fc, 1, "lending")):
        col.number_input(f"{c} {word} rate", min_value=0.0, max_value=100.0, value=float(DEF_RATES[c][i]), step=0.1, format="%.2f",
                         key=f"rate_{'dep' if i == 0 else 'len'}_{c}")
    r3[4].selectbox("Interest basis", BASIS, key="fx_basis", help="Simple interest is usual for periods up to a year.")
    st.caption("Deposit and lending rates are illustrative defaults. Enter your bank's actual quotes. Both rates are used where the hedge involves saving or borrowing.")

    st.markdown("### Hedging instruments")
    it = st.tabs(INSTRUMENTS)
    with it[0]:
        qinput(st, f"Forward rate {qlab}", "fx_fwd", d_["fwd"], help="The rate your bank quotes for the payment date.")
        show_result(RES[0])
    with it[1]:
        f1, f2, f3, f4 = st.columns(4)
        qinput(f1, f"Entry futures price {qlab}", "fx_fin", d_["fin"])
        qinput(f2, f"Closing futures price {qlab}", "fx_fout", d_["fout"])
        f3.selectbox("Contract size is in", ["Foreign", "Home"], key="fx_fcur",
                     format_func=lambda x: f"Foreign currency ({fc})" if x == "Foreign" else f"Home currency ({home})",
                     help="Exchange contracts are sized in one currency, e.g. £62,500 per contract. Choose the currency the contract size is stated in.")
        f4.number_input(f"Contract size ({home if P['fcur'] == 'Home' else fc})", min_value=1.0, value=100_000.0, step=1_000.0, format="%.0f", key="fx_fsize")
        FU = RES[1]["fut"]
        c1, c2, c3 = st.columns(3)
        c1.metric("Contracts required", f"{FU['n']:,}", f"Exact requirement {FU['exact']:,.2f}", delta_color="off",
                  help="Worked out from the amount to hedge, the entry futures price and the contract size, rounded to the nearest whole contract.")
        c2.metric("Hedge position", FU["status"],
                  (f"{FU['diff_c']:+,.2f} contracts ({FU['diff_fc']:+,.0f} {fc}); {FU['cover']:.2%} covered" if FU["status"] != "Fully hedged" else f"{FU['cover']:.2%} covered"),
                  delta_color="off", help="Over-hedged: more than the exposure is covered. Under-hedged: less than the exposure is covered.")
        c3.metric("Hedge efficiency", f"{FU['eff']:.1f}%" if FU["eff"] is not None else "n/a",
                  ("Within 80%-125%" if 80 <= FU["eff"] <= 125 else "Outside 80%-125%") if FU["eff"] is not None else None, delta_color="off",
                  help="Futures gain (loss) divided by the loss (gain) on the underlying exposure between today's spot and the expected spot. 100% is a perfect hedge.")
        show_result(RES[1])
    with it[2]:
        o1, o2, o3 = st.columns(3)
        o1.selectbox("Market", ["Exchange-traded", "OTC"], key="fx_omkt", help="OTC options are tailor-made to the full exposure; exchange-traded options come in standard contracts.")
        qinput(o2, f"Strike price {qlab}", "fx_strike", d_["strike"])
        o3.number_input(f"Premium ({home} per 1 {fc})", min_value=0.0, value=float(d_["prem"]), step=10.0 ** (math.floor(math.log10(d_["prem"])) - 1),
                        format=num_fmt(d_["prem"]), key=f"fx_prem_{home}_{fc}")
        if P["omkt"] == "Exchange-traded":
            o4, o5 = st.columns(2)
            o4.number_input(f"Contract size ({fc})", min_value=1.0, value=100_000.0, step=1_000.0, format="%.0f", key="fx_osize")
            o5.number_input("Number of contracts", min_value=1, value=10, step=1, key="fx_on")
        st.caption(f"A {'call' if P['pay'] else 'put'} option is used because you {'buy' if P['pay'] else 'sell'} {fc}.")
        show_result(RES[2])
    with it[3]:
        s1, s2 = st.columns(2)
        qinput(s1, f"Swap rate {qlab}", "fx_swap", d_["swap"])
        s2.number_input(f"Fee ({home})", min_value=0.0, value=250.0, step=50.0, format="%.2f", key=f"fx_fee_{home}")
        show_result(RES[3])
    with it[4]:
        st.caption("The money market hedge uses the deposit and lending rates and the payment period entered above. There are no extra inputs.")
        show_result(RES[4])

    st.markdown("### Surplus or deficit versus unhedged")
    best = max(RES, key=lambda r: r["gain"])
    fig = go.Figure(go.Bar(y=[r["name"] for r in RES], x=[r["gain"] for r in RES], orientation="h",
                           marker_color=[GREEN if r["gain"] >= 0 else RED for r in RES],
                           text=[money(r["gain"], home, signed=True) for r in RES], textposition="outside", cliponaxis=False))
    fig.add_vline(x=0, line_color=NAVY, line_width=2)
    fig.update_layout(title=(f"{best['name']} gives the largest surplus: {money(best['gain'], home)}" if best["gain"] > 0
                             else f"Every hedge costs more than staying unhedged; smallest deficit is {best['name']}"))
    axes(fig, f"Surplus (+) or deficit (−) versus unhedged ({home})", "Hedging instrument")
    fig_style(fig, 340)
    fig.update_yaxes(autorange="reversed")
    st.plotly_chart(fig, use_container_width=True, key="fx_gain_chart")


# ------------------------------------------------------------------ charts
with tabs["charts"]:
    st.subheader("Charts")
    ds = datasets_view(S, SEL, DISP)
    up = st.file_uploader("Add your own data (CSV: first column labels, second column values)", type="csv", key="csv_up")
    if up is not None:
        try:
            udf = pd.read_csv(up)
            if udf.shape[1] < 2:
                raise ValueError("the file needs at least two columns (labels and values)")
            vals = pd.to_numeric(udf.iloc[:, 1], errors="coerce")
            keep = vals.notna()
            if not keep.any():
                raise ValueError("the second column has no numeric values")
            ds[f"Uploaded: {up.name}"] = dict(labels=udf.iloc[:, 0].astype(str)[keep].tolist(), values=vals[keep].tolist(), unit="",
                                              xt=str(udf.columns[0]), yt=str(udf.columns[1]), note="Your uploaded data.")
        except Exception as exc:
            st.error(f"Could not read that file: {exc}.")
    names = list(ds)
    cc1, cc2 = st.columns([3, 2])
    pick = cc1.selectbox("Dataset", names, key=f"ds_{SEL}_{DISP}")
    kind = cc2.radio("Chart type", ["Bar", "Horizontal bar", "Line", "Pie"], horizontal=True, key="ck")
    d = ds[pick]
    st.plotly_chart(make_chart(kind, d, pick), use_container_width=True, key="chart_main")
    if d.get("note"):
        st.caption(d["note"])
    st.download_button("Download data (CSV)", pd.DataFrame({"label": d["labels"], "value": d["values"]}).to_csv(index=False).encode("utf-8"),
                       file_name="chart_data.csv", mime="text/csv", key="dl_csv")
    st.markdown("### Chart gallery")
    gcols = st.columns(2)
    for i, nm in enumerate(names[:4]):
        dd = ds[nm]
        gcols[i % 2].plotly_chart(make_chart("Line" if is_time_series(dd["labels"]) else "Horizontal bar", dd, nm), use_container_width=True, key=f"gal_{i}")


# ------------------------------------------------------------------ map
# The map follows the market selected in the sidebar. Only these things differ from the original block:
# the heading text, the data source, the centre/zoom, and the uirevision/key (so the view re-centres when the market changes).
MAPV = C["map_all"] if SEL == ALL else C["markets"][SEL]["map"]
with tabs["map"]:
    st.subheader(f"{LABEL} store network")
    st.caption("Geographic view of the listed store locations. The basemap is supplied by OpenStreetMap; marker size reflects the illustrative toiletries revenue values.")
    map_df = pd.DataFrame(entities_view(SEL, DISP)).copy()
    map_df["Revenue"] = map_df["rev"].astype(float)
    fig = px.scatter_map(
        map_df,
        lat="lat",
        lon="lon",
        text="city",
        hover_name="name",
        hover_data={"sector": True, "Revenue": ":.2f", "lat": False, "lon": False, "city": False, "rev": False},
        size="Revenue",
        color="Revenue",
        color_continuous_scale="Blues",
        size_max=25,
        zoom=MAPV["zoom"],
        center={"lat": MAPV["lat"], "lon": MAPV["lon"]},
        map_style="open-street-map",
        title="Store locations and relative revenue exposure",
        height=690,
    )
    fig.update_traces(textposition="top right", marker={"opacity": 0.82})
    fig.update_layout(
        margin=dict(l=0, r=0, t=55, b=0),
        coloraxis_colorbar=dict(title=f"Revenue ({CCY}m)"),
        uirevision=f"store-map-{SEL}",
    )
    st.plotly_chart(fig, use_container_width=True, key=f"store-network-map-{SEL}-{DISP}")
    with st.expander("Store locations and exposure values", expanded=False):
        store_table = map_df[["name", "city", "rev"]].rename(columns={"name": "Store", "city": "Location", "rev": f"Revenue ({CCY}m)"})
        st.dataframe(store_table.sort_values(f"Revenue ({CCY}m)", ascending=False), hide_index=True, use_container_width=True)
