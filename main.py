import customtkinter as ctk

from Auth.Register.register import create_signup_page
from Auth.login.login import create_login_page

# main application

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

root = ctk.CTk()
root.title("Authentication System")
root.geometry("1100x650")

# Page container
container = ctk.CTkFrame(
    root,
)
container.pack(fill="both", expand=True)


# Navigation
def show_login():
    # clear previous page
    for widget in container.winfo_children():
        widget.destroy()

    create_login_page(container, show_signup)


def show_signup():
    for widget in container.winfo_children():
        widget.destroy()
    create_signup_page(container, show_login)

# start the app
show_login()
root.mainloop()
