import requests

cities = {
  'tunis': (36.8,10.18),
  'sfax': (34.74,10.76),
  'sousse': (35.82,10.64)
}

city = input('Choose the city: ').lower()
if city in cities:
  url = f"https://api.open-meteo.com/v1/forecast?latitude={cities[city][0]}&longitude={cities[city][1]}&current_weather=true"
  
  response = requests.get(url)
  data = response.json()
  print(f"{city.capitalize()} temperature : {data['current_weather']['temperature']}°C")
  print(f"Wind: {data['current_weather']['windspeed']} Km/h")
  
  if data['current_weather']['weathercode'] == 0:
    print('Weather condition is clear.')
  elif data['current_weather']['weathercode'] in range(1,4):
    print('Weather condition is cloudy.')
  elif data['current_weather']['weathercode'] == 61:
    print('Its raining better to grab your umbrella.')
  else:
    print(f"Weather code: {data['current_weather']['weathercode']}")
else:
  print('invalid city')
