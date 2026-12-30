import requests

# ключ в личной кабинете яндекс апи погода
access_key = "XXX"

headers = {
    "X-Yandex-Weather-Key": access_key
}

# координаты Дудинки
query = """{
  weatherByPoint(request: { lat: 69.405769, lon: 86.164992 }) {
    now {
      temperature
    }
  }
}"""

response = requests.post('https://api.weather.yandex.ru/graphql/query', headers=headers, json={'query': query})

print(response.content)
