import requests
import pandas as pd
import time

# Tag ID for "Earnings" markets
tag_id = 1013

# API endpoint to get events
events_url = "https://gamma-api.polymarket.com/events"

limit = 200
offset = 0

# Step 1: Collect all events with the "Earnings" tag (both open and closed)
events = []
while True:
    params = {
        'tag_id': tag_id,
        'limit': limit,
        'offset': offset
    }

    response = requests.get(url=events_url, params=params)
    response.raise_for_status()
    data = response.json()

    # Stop when no more events are returned
    if not data:
        break

    events.extend(data)
    offset += 200


# Step 2: Extract all condition IDs from the collected events
events_id = []
for event in events:
    events_id.append(event['markets'][0]['conditionId'])

print(events_id[28])
# Step 3: Download trade data for each condition ID
num = 29
for id in events_id[29:]:
    # API endpoint to get trade data
    url = "https://data-api.polymarket.com/trades"
    all_trades = []
    
    while True:
        params = {
            "limit": limit,
            "takerOnly": "true",
            'market': id,
            'offset': len(all_trades)  # Pagination offset
        }
        
        # Send request to fetch trade data
        response = requests.get(url=url, params=params)
        response.raise_for_status()
        data = response.json()
        
        # Stop if no more data available
        if not data:
            break
        
        # Add trades to the list
        for d in data:
            all_trades.append(d)
            
        # Small delay to avoid API rate limits
        time.sleep(0.5)
    
    # Step 4: Save trades for this condition ID to a CSV file
    data = pd.DataFrame(all_trades)
    data.to_csv(f'polymarket{num}.csv', index=False)
    num += 1
    print('Success✅')
    # Short delay 
    time.sleep(5)

