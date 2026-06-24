import pandas as pd

import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

if response.status_code == 200:

    data = response.json()

    nav_df = pd.DataFrame(data["data"])

    nav_df.to_csv("Data/hdfc_top100_nav.csv", index=False)

    print("NAV data saved successfully!")

else:
    print("Failed to fetch NAV data")
    

