import requests
import pprint

data = {'title': 'foo',
        'body': 'bar',
        'userId': 1}

response = requests.post('https://jsonplaceholder.typicode.com/posts', json=data)
print(response.status_code)
pprint.pprint(response.json())
