import customtkinter as ctk
from PIL import Image
# Window settings
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# System colors
BG=("#F1F5F9","#0F172A")
NAVY="#142D4E"
BLUE ="#2563EB"
WHITE = "#FFFFFF"
BLUE_HOVER="#1D4ED8"
TEXT=("#334155", "#E2E8F0")
BORDER =("#CBD5E1", "#475569")
HEADING = ("#142D4E", "#F1F5F9")
CARD =("#FFFFFF", "#1E293B")
ROW = ("#F1F5F9", "#273449")
FIELD_BG=("#F8FAFC","#0F172A")
MUTED=("#08111E", "#94A3B8")
WHITE="#FFFFFF"
PURPLE="#5422C9"
GREEN="#16A34A"
RED="#DC2626"


window = ctk.CTk()
window.geometry("1250x800")
window.minsize(1050, 700)
window.title("Futuristic Coders - Student Management System")
window.configure(fg_color=BG)

# Load icons
def load_icon(filename, size=(22,22)):
    try:
        
        image = Image.open(f"images/{filename}").convert("RGBA")
        ctk_image = ctk.CTkImage(
            light_image=image, dark_image=image, size=size
            )
        return ctk_image
    except(FileNotFoundError,OSError):
        return None

icons={
    "dashboard": load_icon("dashboard-white.png"),
    "register": load_icon("user-plus-white.png"),
    "students": load_icon("users-white.png"),
    "reports": load_icon("book-open.png"),
    "register": load_icon("book-open.png"),
    "courses": load_icon("book-open.png"),
    "settings": load_icon("book-open.png"),
    
    
    
}



# Main frame
header = ctk.CTkFrame(window, height=72, corner_radius=0, fg_color=NAVY)
header.pack(fill="x")
header.pack_propagate(False)

brand_frame = ctk.CTkFrame(header, fg_color="transparent")
brand_frame.pack(side="left", padx=25, pady=12)


ctk.CTkLabel(brand_frame, text="</>", font=("Arial", 25, "bold"), text_color="#A78BFA").pack(side="left", padx=(0,12))

ctk.CTkLabel(brand_frame, text= "FUTURISTIC CODERS", font=("Arial", 21, "bold"), text_color=WHITE).pack(side="left")
ctk.CTkLabel(header, text= "STUDENT MANGEMENT SYSTEM", font=("Arial", 13, "bold"), text_color="#CBD5E1").pack(side="right", padx=25)

main = ctk.CTkFrame(window, fg_color="transparent")
main.pack(fill="both",expand=True, padx=15, pady=15)

def frame_container(
    master,
    width=200,
    f_color="transparent",
    c_radius=0,
    side="top",
    fill="both",
    padx=0,
    pady=0,
    expand=False
):
    frame = ctk.CTkFrame(
        master,
        width=width,
        fg_color=f_color,
        corner_radius=c_radius
    )

    frame.pack(
        side=side,
        expand=expand,
        fill=fill,
        padx=padx,
        pady=pady
    )

    return frame

sidebar= frame_container(main, 205,NAVY, 12, "left", "y", (0,15) )
sidebar.pack_propagate(False)

ctk.CTkLabel(sidebar, text="Main Menu", font=("Arial", 16, "bold"), text_color="#CBD5E1").pack(anchor="w", padx=22, pady=(28, 18))

content =frame_container(main,f_color="transparent", side="left", fill="both", expand=True)


# pages
dashboard_page= ctk.CTkFrame(content, fg_color="transparent")
registration_page= ctk.CTkFrame(content, fg_color="transparent")
students_page= ctk.CTkFrame(content, fg_color="transparent")
courses_page= ctk.CTkFrame(content, fg_color="transparent")
reports_page= ctk.CTkFrame(content, fg_color="transparent")
settings_page= ctk.CTkFrame(content, fg_color="transparent")

nav_buttons={}
nav_items=[
    ("Dashboard","dashboard"),
    ("Register Student","register"),
    ("Courses","courses"),
    ("Reports","reports"),
    ("Settings","settings")
    
]


for label, icon_key in nav_items:
    btn = ctk.CTkButton(sidebar, text=label, image=icons.get(icon_key), compound="left", anchor="w", height=46, fg_color="transparent", hover_color="#23466F", text_color=WHITE, font=("Arial", 14, "bold"))
    btn.pack(fill="x", padx=12, pady=5)
    nav_buttons[label] =btn







window.mainloop()