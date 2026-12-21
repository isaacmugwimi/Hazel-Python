import customtkinter as ctk
from PIL import Image

# Window settings
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


# System colors
BG = ("#F1F5F9", "#0F172A")
NAVY = "#142D4E"
BLUE = "#2563EB"
WHITE = "#FFFFFF"
BLUE_HOVER = "#1D4ED8"
TEXT = ("#334155", "#E2E8F0")
BORDER = ("#CBD5E1", "#475569")
HEADING = ("#142D4E", "#F1F5F9")
CARD = ("#FFFFFF", "#1E293B")
ROW = ("#F1F5F9", "#273449")
FIELD_BG = ("#F8FAFC", "#0F172A")
MUTED = ("#64748B", "#94A3B8")
WHITE = "#FFFFFF"
PURPLE = "#5422C9"
GREEN = "#16A34A"
RED = "#DC2626"


window = ctk.CTk()
window.geometry("1250x800")
window.minsize(1050, 700)
window.title("Futuristic Coders - Student Management System")
window.configure(fg_color=BG)


# Load icons
def load_icon(filename, size=(22, 22)):
    try:
        image = Image.open(f"images/{filename}").convert("RGBA")

        return ctk.CTkImage(light_image=image, dark_image=image, size=size)

    except (FileNotFoundError, OSError) as error:
        print(f"Icon not loaded: {filename}")
        print(error)
        return None


icons = {
    "dashboard": load_icon("dashboard-white.png"),
    "register": load_icon("user-plus-white.png"),
    "students": load_icon("users-white.png"),
    "courses": load_icon("book-open-white.png"),
    "reports": load_icon("chart-white.png"),
    "settings": load_icon("settings-white.png"),
    "user": load_icon("user-round.png"),
    "save": load_icon("save-white.png"),
    "refresh": load_icon("refresh-white.png"),
    "trash": load_icon("trash-white.png"),
    "edit": load_icon("edit-white.png"),
    "export": load_icon("download-white.png"),
    "import": load_icon("upload-white.png"),
    "card_students":load_icon("users-purple.png"),
    "card_active": load_icon("user-check-green.png"),
    "card_courses": load_icon("book-open-blue.png"),
    "card_today": load_icon("calendar-plus-orange.png"),
}


# General helpers
def make_title(parent, text, subtitle=None):
    ctk.CTkLabel(
        parent, text=text, font=("Arial", 25, "bold"), text_color=HEADING
    ).pack(anchor="w", padx=22, pady=(20, 2))

    if subtitle:
        ctk.CTkLabel(parent, text=subtitle, font=("Arial", 13), text_color=MUTED).pack(
            anchor="w", padx=22, pady=(0, 15)
        )


def make_card(parent, title, value, color, icon_name=None):
    card = ctk.CTkFrame(parent, corner_radius=12, fg_color=CARD)
    card.pack(side="left", fill="both", expand=True, padx=7, pady=7)
    top = ctk.CTkFrame(card, fg_color="transparent")
    top.pack(fill="x", padx=16, pady=(15, 5))

    if icon_name and icons.get(icon_name):
        ctk.CTkLabel(top, text="", image=icons[icon_name]).pack(side="left")

    ctk.CTkLabel(top, text=title, font=("Arial", 13, "bold"), text_color=MUTED).pack(
        side="left", padx=8
    )

    card.value_label = ctk.CTkLabel(
        card, text=str(value), font=("Arial", 30, "bold"), text_color=color
    ).pack(anchor="w", pady=(0, 15), padx=18)

    return card


# Main frame
header = ctk.CTkFrame(window, height=72, corner_radius=0, fg_color=NAVY)
header.pack(fill="x")
header.pack_propagate(False)

brand_frame = ctk.CTkFrame(header, fg_color="transparent")
brand_frame.pack(side="left", padx=25, pady=12)


ctk.CTkLabel(
    brand_frame, text="</>", font=("Arial", 25, "bold"), text_color="#A78BFA"
).pack(side="left", padx=(0, 12))

ctk.CTkLabel(
    brand_frame, text="FUTURISTIC CODERS", font=("Arial", 21, "bold"), text_color=WHITE
).pack(side="left")
ctk.CTkLabel(
    header,
    text="STUDENT MANGEMENT SYSTEM",
    font=("Arial", 13, "bold"),
    text_color="#CBD5E1",
).pack(side="right", padx=25)

main = ctk.CTkFrame(window, fg_color="transparent")
main.pack(fill="both", expand=True, padx=15, pady=15)


def frame_container(
    master,
    width=200,
    f_color="transparent",
    c_radius=0,
    side="top",
    fill="both",
    padx=0,
    pady=0,
    expand=False,
):
    frame = ctk.CTkFrame(master, width=width, fg_color=f_color, corner_radius=c_radius)

    frame.pack(side=side, expand=expand, fill=fill, padx=padx, pady=pady)

    return frame


sidebar = frame_container(main, 205, NAVY, 12, "left", "y", (0, 15))
sidebar.pack_propagate(False)

ctk.CTkLabel(
    sidebar, text="Main Menu", font=("Arial", 16, "bold"), text_color="#CBD5E1"
).pack(anchor="w", padx=22, pady=(28, 18))

content = frame_container(
    main, f_color="transparent", side="left", fill="both", expand=True
)


# pages
dashboard_page = ctk.CTkFrame(content, fg_color="transparent")
registration_page = ctk.CTkFrame(content, fg_color="transparent")
students_page = ctk.CTkFrame(content, fg_color="transparent")
courses_page = ctk.CTkFrame(content, fg_color="transparent")
reports_page = ctk.CTkFrame(content, fg_color="transparent")
settings_page = ctk.CTkFrame(content, fg_color="transparent")

nav_buttons = {}
nav_items = [
    ("Dashboard", "dashboard"),
    ("Register Student", "register"),
    ("Students", "students"),
    ("Courses", "courses"),
    ("Reports", "reports"),
    ("Settings", "settings"),
]


for label, icon_key in nav_items:
    btn = ctk.CTkButton(
        sidebar,
        text=label,
        image=icons.get(icon_key),
        compound="left",
        anchor="w",
        height=46,
        fg_color="transparent",
        hover_color="#23466F",
        text_color=WHITE,
        font=("Arial", 14, "bold"),
    )
    btn.pack(fill="x", padx=12, pady=5)
    nav_buttons[label] = btn

ctk.CTkLabel(
    sidebar, text="Futuristic Coders Academy", font=("Arial", 10), text_color="#94A3BB"
).pack(side="bottom", pady=18)

# Dashboard page
make_title(
    dashboard_page,
    "Dashboard Overview",
    "A quick summary of your student registrations",
)

stats_frame = ctk.CTkFrame(dashboard_page, fg_color="transparent")
stats_frame.pack(fill="x", padx=15, pady=8)

total_card = make_card(stats_frame, "Total Students", 0, PURPLE, "card_students")
active_card = make_card(stats_frame, "Active Students", 0, GREEN, "card_active")
course_card = make_card(stats_frame, "Courses Offered", 0, BLUE, "card_courses")
new_card = make_card(stats_frame, "Registered Today", 0, "#EA580C", "card_today")

recent_frame = ctk.CTkFrame(dashboard_page, fg_color=CARD, corner_radius=12)
recent_frame.pack(fill="x", padx=22, pady=15)

recent_header = ctk.CTkFrame(recent_frame, fg_color="transparent")
recent_header.pack(fill="x", padx=18, pady=15)


ctk.CTkLabel(
    recent_header, text="Recent Students", font=("Arial", 19, "bold"), text_color=HEADING
).pack(side="left")


ctk.CTkButton(
    recent_header, text="View All", font=("Arial", 19, "bold"), text_color=WHITE, width=100, height=32,
    fg_color=BLUE, hover_color=BLUE_HOVER
).pack(side="right")

recent_list = ctk.CTkFrame(recent_frame, fg_color="transparent")
recent_list.pack(fill="both", expand=True,  padx=18, pady=(0,15))


# Registration page
reg_card = ctk.CTkFrame(registration_page, fg_color=CARD, corner_radius=12)
reg_card.pack(fill="both", padx=8, pady=8)

make_title(
    reg_card,
    "Register New Student",
    "Enter the student's details below.",
)






# Navigation
def show_page(page_name):
    for frame in (
        dashboard_page,
        registration_page,
        students_page,
        courses_page,
        reports_page,
        settings_page,
    ):
        frame.pack_forget()

    pages = {
        "Dashboard": dashboard_page,
        "Register Student": registration_page,
        "Students": students_page,
        "Courses": courses_page,
        "Reports": reports_page,
        "Settings": settings_page,
    }

    pages[page_name].pack(fill="both", expand=True)

    for name, button in nav_buttons.items():
        button.configure(
            fg_color=BLUE if name == page_name else "transparent",
            hover_color=BLUE_HOVER if name == page_name else "#23466F",
        )


    # if page_name =="Dashboard":



show_page("Register Student")


window.mainloop()
