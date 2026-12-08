import customtkinter
from pages.home import HomePage
from pages.start import LoginPage
from pages.card_list import CardListPage

customtkinter.set_appearance_mode("system")  # "light", "dark" or "system"
customtkinter.set_default_color_theme("blue")  # "blue", "dark-blue", "green" or "gold"

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("Multiple pages")
        self.geometry("560x340")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # self.username = ""  # data that all pages can read through self.app

        self.login_page = LoginPage(self, on_login=self.login)
        self.main_view = MainView(self, app=self)
        self.login_page.grid(row=0, column=0, sticky="nsew")

    def login(self):
        # self.username = username
        self.login_page.grid_forget()
        self.main_view.grid(row=0, column=0, sticky="nsew")
        self.main_view.show_page("home")

    def logout(self):
        self.main_view.grid_forget()
        self.main_view.reset()
        self.login_page.grid(row=0, column=0, sticky="nsew")

class MainView(customtkinter.CTkFrame):
    """A sidebar with navigation buttons and the area where one page at a time is shown."""

    def __init__(self, master, app):
        super().__init__(master, fg_color="transparent")
        self.app = app
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = customtkinter.CTkFrame(self, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.sidebar.grid_rowconfigure(4, weight=1)

        # all pages are created once and placed in the same grid cell, only one of them is visible
        self.pages = {
            "home": HomePage(self, app),
            "cardlist" : CardListPage(self, app),
        }
        for page in self.pages.values():
            page.grid(row=0, column=1, padx=30, pady=30, sticky="nsew")
            page.grid_remove()

        self.nav_buttons = {}
        # List of page buttons
        for row, (name, text) in enumerate([("home", "Home"), ("cardlist", "Card List")]):
            button = customtkinter.CTkButton(self.sidebar, text=text, anchor="w", fg_color="transparent",
                                             text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"),
                                             command=lambda n=name: self.show_page(n))
            button.grid(row=row, column=0, padx=10, pady=(10 if row == 0 else 0, 5), sticky="ew")
            self.nav_buttons[name] = button

        self.back_button = customtkinter.CTkButton(self.sidebar, text="Back", command=self.go_back)
        self.back_button.grid(row=3, column=0, padx=10, pady=(20, 0), sticky="ew")
        self.logout_button = customtkinter.CTkButton(self.sidebar, text="Log out", command=app.logout)
        self.logout_button.grid(row=5, column=0, padx=10, pady=10, sticky="ew")

        self.current = None
        self.history = []

    def show_page(self, name, remember=True):
        if name == self.current:
            return
        if self.current is not None:
            self.pages[self.current].grid_remove()
            if remember:
                self.history.append(self.current)

        self.current = name
        self.pages[name].grid()  # grid() without arguments restores the options from before grid_remove()
        self.pages[name].on_show()

        for button_name, button in self.nav_buttons.items():
            button.configure(fg_color=("gray75", "gray25") if button_name == name else "transparent")
        self.back_button.configure(state="normal" if self.history else "disabled")

    def go_back(self):
        if self.history:
            self.show_page(self.history.pop(), remember=False)

    def reset(self):
        if self.current is not None:
            self.pages[self.current].grid_remove()
        self.current = None
        self.history = []

app = App()
app.mainloop()