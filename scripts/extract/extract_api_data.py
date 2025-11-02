"""
Extract data from public API endpoint.
"""
import requests
import pandas as pd

def extract_from_api(api_url):
    response = requests.get(api_url)
    response.raise_for_status()
    data = response.json()
    return pd.DataFrame(data)
