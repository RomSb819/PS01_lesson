import requests

img = "https://cdn.7days.ru/pic/5e9/976912/1413663/86.jpg"
response=requests.get(img)

with open("test.jpg", "wb") as file:
    file.write(response.content)