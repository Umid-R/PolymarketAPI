import requests
import pandas as pd
import time

# Will PepsiCo (PEP) beat quarterly earnings?
condition_id='0x4a84f18a410227e4579a509b346913dde3664ce5f332d77ab37cab7aca1e35bc' 

# Url for Get Trades
url = "https://data-api.polymarket.com/trades"
all_trades=[]
limit=100  # Seems like  API does not allow  to get more than 200 trades at once



while True:
    params = {"limit":limit,
          "takerOnly":"true",
          'market':condition_id,
          'offset':len(all_trades) # pagination
          }
    
    # Get request to the endpoint
    response=requests.get(url=url, params=params)
    response.raise_for_status()
    data=response.json()
    
    # If no more data
    if not data:
        break
    
    # Add data to the list
    for d in data:
        all_trades.append(d)
        
    time.sleep(0.5)
 
 
# Save to CSV   
data=pd.DataFrame(all_trades)
data.to_csv('polymarket.csv',index=False)

# Wait for 1 sec
time.sleep(1)


# Read from CSV
data=pd.read_csv('polymarket.csv')

# Some info about table
print(data.info())
print(data.describe())