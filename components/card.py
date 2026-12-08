import customtkinter
from PIL import Image
from io import BytesIO
import requests

def getImage(url):
    response = requests.get(url)
    response.raise_for_status()
    pil_image = Image.open(BytesIO(response.content))
    return pil_image

class CardComponent(customtkinter.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app
        my_image = customtkinter.CTkImage(light_image=getImage("https://www.optcgapi.com/media/static/Card_Images/OP18-001_taPDnHb.jpg"), size=(50, 70))
        image_label = customtkinter.CTkLabel(self, image=my_image, text="") 
        image_label.grid(row=0, column=0, sticky="ew")

    def on_show(self):
        print("Test")

        #https://www.optcgapi.com/media/static/Card_Images/OP18-001_taPDnHb.jpg