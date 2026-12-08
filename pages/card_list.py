import customtkinter
import requests
from components.card import CardComponent

def button_callback():
        print("button pressed")

def testcards():
     return []

class CardListPage(customtkinter.CTkScrollableFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app
        self.button = customtkinter.CTkButton(self, text="my button", command=button_callback)
        self.grid_columnconfigure((0, 1), weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.button.grid(row=0, column=0, padx=20, pady=20, sticky="nsew", columnspan=2)
        # self.checkboxes = []
        self.cards = []
        for x in range(10):
            # checkbox = customtkinter.CTkCheckBox(self, text=f"checkbox {x}")
            # checkbox.grid(row= (x + 1) if x % 2 == 0 else x, column= (x % 2) + 1, padx=20, pady=(0, 20), sticky="w")
            # self.checkboxes.append(checkbox)
            card = CardComponent(self, app)
            card.grid(row= (x + 1) if x % 2 == 0 else x, column= (x % 2), sticky="nsew")
            self.cards.append(card)

    def on_show(self):
        print("Test")
         