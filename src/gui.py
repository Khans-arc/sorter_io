import tkinter as tk
from tkinter import filedialog, messagebox
from watcher import FolderWatcher
from organizer import organize_folder
from config import save_config, load_config

selected_folder = ""
watcher = FolderWatcher()

def start_watcher():
    if not selected_folder:
        messagebox.showwarning("No Folder Selected", "Choose a folder first.")
        set_status("No folder selected", WARNING)
        return

    watcher.start(selected_folder, add_log)
    set_status("Auto-sort running", SUCCESS)
    add_log("Auto-sort watcher started.")


def stop_watcher():
    watcher.stop()
    set_status("Auto-sort stopped", WARNING)
    add_log("Auto-sort watcher stopped.")

# ---------- Colors ----------
BG = "#0f172a"
PANEL = "#111827"
CARD = "#1e293b"
TEXT = "#f8fafc"
MUTED = "#94a3b8"
ACCENT = "#38bdf8"
ACCENT_DARK = "#0284c7"
SUCCESS = "#22c55e"
WARNING = "#f59e0b"
BORDER = "#334155"


def choose_folder():
    global selected_folder

    folder = filedialog.askdirectory()

    if folder:
        selected_folder = folder
        save_config({"watch_folder": selected_folder})
        folder_value.config(text=folder)
        set_status("Folder selected", SUCCESS)
        add_log(f"Selected folder: {folder}")


def sort_files():
    if not selected_folder:
        messagebox.showwarning("No Folder Selected", "Choose a folder first.")
        set_status("No folder selected", WARNING)
        return

    try:
        set_status("Sorting files...", ACCENT)
        add_log("Sorting started...")
        root.update_idletasks()

        moved_files = organize_folder(selected_folder)

        if not moved_files:
            set_status("Nothing to sort", WARNING)
            add_log("No files found to sort.")
            return

        for file in moved_files:
            add_log(
                f"Moved {file['file_name']} → {file['category']}"
            )

        set_status(f"Sorted {len(moved_files)} files", SUCCESS)
        add_log("Sorting completed successfully.")

    except Exception as e:
        set_status("Error", WARNING)
        add_log(f"Error: {e}")
        messagebox.showerror("Error", str(e))


def set_status(message, color):
    status_dot.config(bg=color)
    status_text.config(text=message)


def add_log(message):
    log_box.config(state="normal")
    log_box.insert(tk.END, f"• {message}\n")
    log_box.see(tk.END)
    log_box.config(state="disabled")


def create_button(parent, text, command, bg=ACCENT, fg="#020617"):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg,
        fg=fg,
        activebackground=ACCENT_DARK,
        activeforeground="#ffffff",
        relief="flat",
        bd=0,
        padx=18,
        pady=10,
        font=("Arial", 11, "bold"),
        cursor="hand2"
    )
    return button


root = tk.Tk()
root.title("Sorter IO - Smart Folder Organizer")
root.geometry("820x520")
root.minsize(760, 480)
root.configure(bg=BG)


# ---------- Layout ----------
container = tk.Frame(root, bg=BG)
container.pack(fill="both", expand=True)

sidebar = tk.Frame(container, bg=PANEL, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

main = tk.Frame(container, bg=BG)
main.pack(side="right", fill="both", expand=True, padx=28, pady=28)


# ---------- Sidebar ----------
logo = tk.Label(
    sidebar,
    text="Sorter IO",
    bg=PANEL,
    fg=TEXT,
    font=("Arial", 20, "bold")
)
logo.pack(anchor="w", padx=22, pady=(28, 4))

tagline = tk.Label(
    sidebar,
    text="Smart local folder\norganization.",
    bg=PANEL,
    fg=MUTED,
    justify="left",
    font=("Arial", 10)
)
tagline.pack(anchor="w", padx=22)

divider = tk.Frame(sidebar, bg=BORDER, height=1)
divider.pack(fill="x", padx=22, pady=24)

nav1 = tk.Label(
    sidebar,
    text="● Folder Sorter",
    bg=PANEL,
    fg=ACCENT,
    font=("Arial", 11, "bold")
)
nav1.pack(anchor="w", padx=22, pady=8)

nav2 = tk.Label(
    sidebar,
    text="○ Auto Watcher",
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 11)
)
nav2.pack(anchor="w", padx=22, pady=8)

nav3 = tk.Label(
    sidebar,
    text="○ Rules",
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 11)
)
nav3.pack(anchor="w", padx=22, pady=8)

version = tk.Label(
    sidebar,
    text="v1.0 local utility",
    bg=PANEL,
    fg=MUTED,
    font=("Arial", 9)
)
version.pack(side="bottom", anchor="w", padx=22, pady=22)


# ---------- Header ----------
header = tk.Label(
    main,
    text="Folder Sorter",
    bg=BG,
    fg=TEXT,
    font=("Arial", 26, "bold")
)
header.pack(anchor="w")

subheader = tk.Label(
    main,
    text="Choose a messy folder and clean it into organized file categories.",
    bg=BG,
    fg=MUTED,
    font=("Arial", 11)
)
subheader.pack(anchor="w", pady=(4, 24))


# ---------- Card: folder selection ----------
folder_card = tk.Frame(main, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
folder_card.pack(fill="x", pady=(0, 18))

folder_inner = tk.Frame(folder_card, bg=CARD)
folder_inner.pack(fill="x", padx=22, pady=20)

folder_title = tk.Label(
    folder_inner,
    text="Selected Folder",
    bg=CARD,
    fg=TEXT,
    font=("Arial", 13, "bold")
)
folder_title.pack(anchor="w")

folder_value = tk.Label(
    folder_inner,
    text="No folder selected.",
    bg=CARD,
    fg=MUTED,
    wraplength=500,
    justify="left",
    font=("Arial", 10)
)
folder_value.pack(anchor="w", pady=(6, 16))

button_row = tk.Frame(folder_inner, bg=CARD)
button_row.pack(anchor="w")

choose_button = create_button(button_row, "Choose Folder", choose_folder)
choose_button.pack(side="left", padx=(0, 10))

sort_button = create_button(button_row, "Sort Current Files", sort_files, bg="#22c55e")
sort_button.pack(side="left")

start_button = create_button(button_row, "Start Auto-Sort", start_watcher, bg=ACCENT)
start_button.pack(side="left", padx=(10, 0))

stop_button = create_button(button_row, "Stop", stop_watcher, bg="#ef4444", fg="#ffffff")
stop_button.pack(side="left", padx=(10, 0))

# ---------- Status Row ----------
status_card = tk.Frame(main, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
status_card.pack(fill="x", pady=(0, 18))

status_inner = tk.Frame(status_card, bg=CARD)
status_inner.pack(fill="x", padx=22, pady=16)

status_label = tk.Label(
    status_inner,
    text="Status",
    bg=CARD,
    fg=MUTED,
    font=("Arial", 10, "bold")
)
status_label.pack(anchor="w")

status_row = tk.Frame(status_inner, bg=CARD)
status_row.pack(anchor="w", pady=(8, 0))

status_dot = tk.Label(
    status_row,
    bg=WARNING,
    width=2,
    height=1
)
status_dot.pack(side="left", padx=(0, 8))

status_text = tk.Label(
    status_row,
    text="Idle",
    bg=CARD,
    fg=TEXT,
    font=("Arial", 11)
)
status_text.pack(side="left")


# ---------- Activity Log ----------
log_card = tk.Frame(main, bg=CARD, highlightbackground=BORDER, highlightthickness=1)
log_card.pack(fill="both", expand=True)

log_inner = tk.Frame(log_card, bg=CARD)
log_inner.pack(fill="both", expand=True, padx=22, pady=18)

log_title = tk.Label(
    log_inner,
    text="Activity Log",
    bg=CARD,
    fg=TEXT,
    font=("Arial", 13, "bold")
)
log_title.pack(anchor="w", pady=(0, 10))

log_box = tk.Text(
    log_inner,
    height=8,
    bg="#020617",
    fg="#cbd5e1",
    insertbackground=TEXT,
    relief="flat",
    bd=0,
    padx=12,
    pady=12,
    font=("Consolas", 10),
    state="disabled"
)
log_box.pack(fill="both", expand=True)

add_log("Sorter IO ready.")

root.mainloop()
