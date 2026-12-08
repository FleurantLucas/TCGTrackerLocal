import customtkinter

class HomePage(customtkinter.CTkFrame):
    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app
        self.welcome_label = customtkinter.CTkLabel(self, text="", font=customtkinter.CTkFont(size=20))
        self.welcome_label.grid(row=0, column=0, sticky="w")

    def on_show(self):
        self.welcome_label.configure(text=f"Welcome To the TCG Tracker App!")