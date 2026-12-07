import customtkinter

customtkinter.set_appearance_mode("system")  # "light", "dark" or "system"
customtkinter.set_default_color_theme("blue")  # "blue", "dark-blue", "green" or "gold"


class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("Greeting")
        self.geometry("360x180")
        self.grid_columnconfigure(0, weight=1)

        self.entry = customtkinter.CTkEntry(self, placeholder_text="Your name")
        self.entry.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="ew")
        self.entry.bind("<Return>", self.greet)

        self.button = customtkinter.CTkButton(self, text="Say hello", command=self.greet)
        self.button.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        self.label = customtkinter.CTkLabel(self, text="")
        self.label.grid(row=2, column=0, padx=20, pady=(10, 20))

    def greet(self, event=None):
        name = self.entry.get().strip()
        if name:
            self.label.configure(text=f"Hello, {name}!")
        else:
            self.label.configure(text="Please enter your name.")


app = App()
app.mainloop()