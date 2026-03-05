import requests
from tkinter import *
from PIL import Image, ImageTk
from io import BytesIO

API = "53793cd16493976974eba7c857d82d9d"


def get_weather():
    city = city_entry.get()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric&lang=ru"
    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        result_label.config(text="Город не найден")
        return

    temp = data["main"]["temp"]
    description = data["weather"][0]["description"]
    icon = data["weather"][0]["icon"]

    result_label.config(text=f"{temp}°C\n{description}")

    icon_url = f"http://openweathermap.org/img/wn/{icon}@2x.png"
    icon_response = requests.get(icon_url)

    img_data = icon_response.content
    img = Image.open(BytesIO(img_data))
    img = ImageTk.PhotoImage(img)

    icon_label.config(image=img)
    icon_label.image = img


root = Tk()
root.title("Погода")
root.geometry("500x350")


title = Label(root, text="Введите город", font=("Arial", 14))
title.pack(pady=10)

city_entry = Entry(root, font=("Arial", 12))
city_entry.pack(pady=5)


btn = Button(root, text="Показать погоду", command=get_weather)
btn.pack(pady=10)

result_label = Label(root, text="", font=("Arial", 16))
result_label.pack(pady=10)

icon_label = Label(root)
icon_label.pack()

root.mainloop()
