import requests
from tkinter import *
from PIL import Image, ImageTk
from io import BytesIO


def show_image(image_url):
    response = requests.get(image_url)
    img_data = response.content
    img = Image.open(BytesIO(img_data))
    img = img.resize((350, 350))
    img = ImageTk.PhotoImage(img)
    image_label.config(image=img)
    image_label.image = img


def get_cat():
    url = "https://api.thecatapi.com/v1/images/search"

    response = requests.get(url)
    data = response.json()

    image_url = data[0]["url"]

    show_image(image_url)


def get_dog():
    url = "https://dog.ceo/api/breeds/image/random"
    response = requests.get(url)
    data = response.json()
    image_url = data["message"]
    show_image(image_url)

root = Tk()
root.title("Коты и собаки")
root.geometry("400x450")

title = Label(root, text="Коты и собаки", font=("Arial", 16))
title.pack(pady=10)

cat_button = Button(root, text="Получить кота", command=get_cat)
cat_button.pack(pady=5)

dog_button = Button(root, text="Получить собаку", command=get_dog)
dog_button.pack(pady=5)

image_label = Label(root)
image_label.pack(pady=20)

root.mainloop()
