import pprint
import requests

params = {
    'userid': '1', }

response = requests.get('https://jsonplaceholder.typicode.com/posts', params=params)
pprint.pprint(response.json())