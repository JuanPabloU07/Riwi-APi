import requests

city = input("Ingrese una ciudad: ")

url = "http://api.openweathermap.org/data/2.5/weather?q={}&appid=40cc6c5a391b95746b7147afe9ea483e".format(city)


response = requests.get(url)

data = response.json()

temp = int(data["main"]["temp"] - 273.15)
wind_speed = data["wind"]["speed"]

latitude = data["coord"]["lat"]
longitude = data["coord"]["lon"]

descripcion = data["weather"][0]["description"]

print("Temperatura: ", temp,"°")
print("Velocidad del viento: ", wind_speed)
print("Latitud: ", latitude)
print("Longitud: ", longitude)
print("Descripcion: ", descripcion)
