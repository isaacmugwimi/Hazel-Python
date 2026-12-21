from tkinter import messagebox
import re
import customtkinter as ctk
from PIL import Image

# settings
BG="#F8F8FC"
PURPLE = "#5422C9" 
DARK= "#11143D"
TEXT="#454260"
BORDER= "#A6A6C5"



root = ctk.CTk()
root.geometry("1200x750")
root.title("Futuristic Coders Academy - Register")
root.configure(fg_color=BG)

# load images 
left_image = ctk.CTkImage(
    light_image=Image.open("images/register.png"),
    size=(500,600)
)

user_icon = ctk.CTkImage(
    light_image=Image.open("images/user-round.png"),
    size=(25,25)
)

mail = ctk.CTkImage(
    light_image=Image.open("images/mail.png"),
    size=(25,25)
)

lock_icon = ctk.CTkImage(
    light_image=Image.open("images/lock-keyhole.png"),
    size=(25,25)
)

# Main Frame

main_frame = ctk.CTkFrame(root, fg_color=BG)
main_frame.pack(fill="both", expand=True)
main_frame.grid_columnconfigure(0, weight=4)
main_frame.grid_columnconfigure(1, weight=7)
main_frame.grid_rowconfigure(0, weight=1)


# Left Frame
left_frame = ctk.CTkFrame(main_frame, fg_color="#4616A8", corner_radius=0)
left_frame.grid(row=0, column=0, sticky="nsew")
image_label= ctk.CTkLabel(left_frame, image=left_image, text="" )
image_label.place(relx=0.5, rely=0.5, anchor="center")

top_frame= ctk.CTkFrame(left_frame, fg_color="transparent")
top_frame.place(x=35, y=35)
academy_name = ctk.CTkLabel(left_frame, text="</> Futuristic Coders\n     Academy", font=("Arial", 23,"bold"), text_color="white", justify="center")
academy_name.pack(side="left")

# right frame
right_frame = ctk.CTkFrame(main_frame, fg_color=BG, corner_radius=0)
right_frame.grid(row=0, column=1, sticky="nsew")
# Heading 

heading = ctk.CTkLabel(right_frame, text="Create Account", font=("Arial", 38,"bold"), text_color=DARK, justify="center")
heading.pack(pady=(45, 5))

subtitle = ctk.CTkLabel(right_frame, text="Register to get started", font=("Arial", 20), text_color=TEXT, justify="center")
subtitle.pack(pady=(0, 35))

# input function 
def create_input(parent, placeholder, icon, show=None):
    
    input_frame =ctk.CTkFrame(parent, fg_color="white", border_width=1, height=60, border_color=BORDER, corner_radius=12)
    input_frame.pack(fill="x", padx=60, pady=10)
    input_frame.pack_propagate(False)

    icon_label= ctk.CTkLabel(input_frame, image=icon, text="")
    icon_label.pack(side="left", padx=(18, 12))

    entry = ctk.CTkEntry(input_frame, placeholder_text=placeholder, font=("Arial", 17),show= show, text_color=DARK, placeholder_text_color="#77758C", height=45, fg_color="transparent", border_width=0)
    entry.pack(side="left", padx=(0,15), fill="x", expand = True)
    
    return entry

# form field 
name_entry = create_input(right_frame, "Full Name", user_icon, )
email_entry = create_input(right_frame, "Email Address", mail, )
password_entry = create_input(right_frame, "Password", lock_icon, show="*" )
confirm_entry = create_input(right_frame, "Confirm Password", lock_icon, show="*" )

def reset_inputs():
    name_entry.delete("0", "end")
    email_entry.delete("0","end")
    password_entry.delete("0","end")
    confirm_entry.delete("0","end")

def register():
    
    user_name = name_entry.get().strip()
    user_email = email_entry.get().strip()
    user_password = password_entry.get().strip()
    user_confirm_password = confirm_entry.get().strip()
    # input validation
    
    if not user_name  or not user_email or not user_password or not user_confirm_password:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields."
        )
        return
    
    name_pattern = r"^[A-Z][a-z]+(?: [A-Z][a-z]+)*$"
    
    if not re.fullmatch(name_pattern, user_name):
        messagebox.showerror("Invalid Name", "Name should contain letters only.")
        return
    
    
    pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if not re.match(pattern, user_email):
         messagebox.showwarning("Invalid Email", "Please enter a valid email.")
         return
    
   
    
    if user_password != user_confirm_password:
        messagebox.showerror(
            "Password Error", "Password do not match!"
        )
        return

    
    messagebox.showinfo("Registration Successful", f"Welcome {user_name}!\nYour account has been created.")
    reset_inputs()
    





# register button
register_button= ctk.CTkButton(right_frame, text= "Register", font=("Arial", 19, "bold"), fg_color=PURPLE, command=register, hover_color="#40169E", height=62, corner_radius=12)
register_button.pack(side="left", padx=60, pady= (28, 20))

# reset button
reset_button= ctk.CTkButton(right_frame, text= "Reset", font=("Arial", 19, "bold"), fg_color=PURPLE, command=reset_inputs, hover_color="#40169E", height=62, corner_radius=12)
reset_button.pack(side="right", padx=60, pady= (28, 20))

# login text 
login_frame= ctk.CTkFrame(right_frame, fg_color="transparent")
login_frame.pack(pady=5)
login_label= ctk.CTkLabel(login_frame, text="Already have an account?", font=("Arial", 16), text_color=TEXT)
login_label.pack(side="left", padx=5)


# login button 
login_button= ctk.CTkButton(login_frame, text= "Login", text_color=PURPLE, command=lambda:messagebox.showinfo("Login", "Login Page Coimg soon!"),
                            font=("Arial", 16, "bold"), fg_color="transparent", hover=False, width=55
                            )
login_button.pack(side ="left")








root.mainloop()
