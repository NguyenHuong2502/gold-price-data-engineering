import requests
url = "https://giavang.now/api/prices?type=SJL1L10"
def fetch_data(url):
    response = requests.get(url, timeout = 30)
    response.raise_for_status()
    data = response.json()
    return data 


