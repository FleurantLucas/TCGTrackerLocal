import customtkinter

class LoginPage(customtkinter.CTkFrame):
    def __init__(self, master, on_login):
        super().__init__(master, fg_color="transparent")
        self.on_login = on_login
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 4), weight=1)  # empty rows above and below center the content

        self.title_label = customtkinter.CTkLabel(self, text="Welcome", font=customtkinter.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=1, column=0, pady=(0, 20))
        # self.username_entry = customtkinter.CTkEntry(self, placeholder_text="Username", width=220)
        # self.username_entry.grid(row=2, column=0, pady=(0, 10))
        # self.username_entry.bind("<Return>", self.login)
        self.login_button = customtkinter.CTkButton(self, text="Log in", width=220, command=self.login)
        self.login_button.grid(row=3, column=0)

    def login(self, event=None):
        # username = self.username_entry.get().strip()
        # if username:
        #     self.username_entry.delete(0, "end")
        self.on_login()