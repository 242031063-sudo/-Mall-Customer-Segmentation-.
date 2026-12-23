
import tkinter as tk
from tkinter import ttk, messagebox
from collections import Counter
from datetime import datetime
import re
import math

# ==================================================
# SPAM SMS FILTER - MACHINE LEARNING PROJECT
# GUI: PYTHON TKINTER
# MODEL: NAIVE BAYES
# ==================================================

# ---------------- TRAINING DATA ----------------

training_data = [
    ("hello how are you", "ham"),
    ("see you tomorrow", "ham"),
    ("please call me later", "ham"),
    ("send me your notes", "ham"),
    ("good morning friend", "ham"),
    ("i am going home", "ham"),
    ("thank you for your help", "ham"),
    ("are you coming today", "ham"),
    ("happy birthday dear", "ham"),
    ("lets meet tomorrow", "ham"),
    ("your class starts today", "ham"),
    ("where are you now", "ham"),
    ("congratulations you won a free prize", "spam"),
    ("claim your free reward now", "spam"),
    ("you won 10000 dollars", "spam"),
    ("get free money now", "spam"),
    ("win a brand new car", "spam"),
    ("click here to claim your prize", "spam"),
    ("urgent claim your cash reward", "spam"),
    ("you are a lucky winner", "spam"),
    ("free gift waiting for you", "spam"),
    ("limited offer buy now", "spam"),
    ("get a free loan instantly", "spam"),
    ("exclusive cash bonus offer", "spam")
]

# ---------------- NAIVE BAYES MODEL ----------------

def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())


class SpamDetector:

    def __init__(self):
        self.words = {
            "spam": Counter(),
            "ham": Counter()
        }

        self.class_count = Counter()
        self.vocabulary = set()

        for message, label in training_data:
            tokens = tokenize(message)
            self.words[label].update(tokens)
            self.class_count[label] += 1
            self.vocabulary.update(tokens)

    def predict(self, message):

        tokens = tokenize(message)

        if not tokens:
            return None, 0

        scores = {}
        total_messages = sum(self.class_count.values())

        for label in ("spam", "ham"):

            score = math.log(
                self.class_count[label] / total_messages
            )

            total_words = sum(self.words[label].values())

            for word in tokens:

                probability = (
                    self.words[label][word] + 1
                ) / (
                    total_words + len(self.vocabulary) + 1
                )

                score += math.log(probability)

            scores[label] = score

        maximum = max(scores.values())

        probabilities = {
            label: math.exp(value - maximum)
            for label, value in scores.items()
        }

        spam_probability = (
            probabilities["spam"] /
            sum(probabilities.values())
        ) * 100

        if scores["spam"] > scores["ham"]:
            return "SPAM", spam_probability

        return "NORMAL", 100 - spam_probability


detector = SpamDetector()

# ---------------- COLOR THEME ----------------

BG = "#10101B"
PANEL = "#1B1B2B"
CARD = "#25253A"
CARD2 = "#202034"
PURPLE = "#9365FF"
LIGHT_PURPLE = "#B49AFF"
WHITE = "#FFFFFF"
GRAY = "#A4A4BA"
GREEN = "#35D6A0"
RED = "#FF5877"
BLUE = "#55A9FF"

# ---------------- MAIN WINDOW ----------------

root = tk.Tk()
root.title("Spam SMS Filter | Security Dashboard")
root.configure(bg=BG)
root.geometry("1200x800")
root.minsize(850, 600)

try:
    root.state("zoomed")
except tk.TclError:
    pass

total_scans = 0
spam_scans = 0
normal_scans = 0

# ==================================================
# SCROLLABLE PAGE
# ==================================================

outer = tk.Frame(root, bg=BG)
outer.pack(fill="both", expand=True)

canvas = tk.Canvas(
    outer,
    bg=BG,
    highlightthickness=0
)

scrollbar = ttk.Scrollbar(
    outer,
    orient="vertical",
    command=canvas.yview
)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

canvas.configure(yscrollcommand=scrollbar.set)

page = tk.Frame(canvas, bg=BG)

page_window = canvas.create_window(
    (0, 0),
    window=page,
    anchor="nw"
)

def update_scroll(event=None):
    canvas.configure(scrollregion=canvas.bbox("all"))

def resize_page(event):
    canvas.itemconfigure(page_window, width=event.width)

page.bind("<Configure>", update_scroll)
canvas.bind("<Configure>", resize_page)

def mouse_scroll(event):
    canvas.yview_scroll(
        int(-1 * (event.delta / 120)),
        "units"
    )

canvas.bind_all("<MouseWheel>", mouse_scroll)

# ==================================================
# HEADER
# ==================================================

header = tk.Frame(page, bg=BG)
header.pack(fill="x", padx=35, pady=(25, 10))

logo_area = tk.Frame(header, bg=BG)
logo_area.pack(side="left")

tk.Label(
    logo_area,
    text="◈",
    font=("Arial", 31, "bold"),
    bg=BG,
    fg=PURPLE
).pack(side="left", padx=(0, 10))

title_area = tk.Frame(logo_area, bg=BG)
title_area.pack(side="left")

tk.Label(
    title_area,
    text="SPAM SMS FILTER",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    title_area,
    text="INTELLIGENT MESSAGE SECURITY SYSTEM",
    font=("Arial", 9, "bold"),
    bg=BG,
    fg=GRAY
).pack(anchor="w", pady=3)

status_area = tk.Frame(header, bg=PANEL, padx=15, pady=10)
status_area.pack(side="right")

tk.Label(
    status_area,
    text="● SYSTEM ONLINE",
    font=("Arial", 10, "bold"),
    bg=PANEL,
    fg=GREEN
).pack()

# ==================================================
# WELCOME SECTION
# ==================================================

welcome = tk.Frame(page, bg=BG)
welcome.pack(fill="x", padx=40, pady=(20, 20))

tk.Label(
    welcome,
    text="Smart Message Detection",
    font=("Arial", 23, "bold"),
    bg=BG,
    fg=WHITE
).pack(anchor="w")

tk.Label(
    welcome,
    text="Protect your inbox by identifying spam and suspicious messages.",
    font=("Arial", 11),
    bg=BG,
    fg=GRAY
).pack(anchor="w", pady=(7, 0))

# ==================================================
# STATISTICS CARDS
# ==================================================

stats = tk.Frame(page, bg=BG)
stats.pack(fill="x", padx=30, pady=(0, 22))

def create_stat(parent, title, value, color, subtitle):

    box = tk.Frame(
        parent,
        bg=PANEL,
        padx=20,
        pady=18,
        highlightbackground=CARD,
        highlightthickness=1
    )

    box.pack(side="left", fill="both", expand=True, padx=7)

    tk.Label(
        box,
        text=title,
        font=("Arial", 10, "bold"),
        bg=PANEL,
        fg=GRAY
    ).pack(anchor="w")

    number = tk.Label(
        box,
        text=value,
        font=("Arial", 27, "bold"),
        bg=PANEL,
        fg=color
    )
    number.pack(anchor="w", pady=(8, 3))

    tk.Label(
        box,
        text=subtitle,
        font=("Arial", 9),
        bg=PANEL,
        fg=GRAY
    ).pack(anchor="w")

    return number


total_label = create_stat(
    stats, "TOTAL SCANNED", "0", WHITE,
    "Messages analyzed"
)

spam_label = create_stat(
    stats, "SPAM DETECTED", "0", RED,
    "Suspicious messages"
)

normal_label = create_stat(
    stats, "NORMAL MESSAGES", "0", GREEN,
    "Safe-looking messages"
)

# ==================================================
# MAIN TWO COLUMN LAYOUT
# ==================================================

body = tk.Frame(page, bg=BG)
body.pack(fill="x", padx=30, pady=5)

body.grid_columnconfigure(0, weight=3)
body.grid_columnconfigure(1, weight=2)

# ---------------- LEFT PANEL ----------------

left = tk.Frame(
    body,
    bg=PANEL,
    padx=22,
    pady=22
)

left.grid(
    row=0,
    column=0,
    sticky="nsew",
    padx=(0, 10)
)

tk.Label(
    left,
    text="01  /  MESSAGE ANALYZER",
    font=("Arial", 13, "bold"),
    bg=PANEL,
    fg=PURPLE
).pack(anchor="w")

tk.Label(
    left,
    text="Enter or paste your SMS message below.",
    font=("Arial", 10),
    bg=PANEL,
    fg=GRAY
).pack(anchor="w", pady=(13, 10))

message_box = tk.Text(
    left,
    height=7,
    font=("Arial", 12),
    bg=BG,
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat",
    wrap="word",
    padx=15,
    pady=15
)

message_box.pack(fill="x")

# ---------------- RESULT PANEL ----------------

result_card = tk.Frame(
    left,
    bg=CARD,
    padx=18,
    pady=18
)

result_card.pack(fill="x", pady=18)

tk.Label(
    result_card,
    text="ANALYSIS RESULT",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=GRAY
).pack(anchor="w")

result_title = tk.Label(
    result_card,
    text="WAITING FOR ANALYSIS",
    font=("Arial", 19, "bold"),
    bg=CARD,
    fg=WHITE
)

result_title.pack(anchor="w", pady=(12, 5))

result_description = tk.Label(
    result_card,
    text="Your SMS classification will appear here.",
    font=("Arial", 10),
    bg=CARD,
    fg=GRAY,
    wraplength=500,
    justify="left"
)

result_description.pack(anchor="w", pady=5)

risk_label = tk.Label(
    result_card,
    text="RISK LEVEL: --",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=WHITE
)

risk_label.pack(anchor="w", pady=(12, 5))

confidence_label = tk.Label(
    result_card,
    text="CONFIDENCE SCORE: --",
    font=("Arial", 10, "bold"),
    bg=CARD,
    fg=LIGHT_PURPLE
)

confidence_label.pack(anchor="w", pady=5)

# Confidence bar

progress_bg = tk.Frame(
    result_card,
    bg="#41415A",
    height=9
)

progress_bg.pack(fill="x", pady=(10, 3))
progress_bg.pack_propagate(False)

progress_fill = tk.Frame(
    progress_bg,
    bg=PURPLE,
    width=0
)

progress_fill.place(
    x=0,
    y=0,
    relheight=1,
    relwidth=0
)

# ---------------- RIGHT PANEL ----------------

right = tk.Frame(
    body,
    bg=PANEL,
    padx=18,
    pady=22
)

right.grid(
    row=0,
    column=1,
    sticky="nsew",
    padx=(10, 0)
)

tk.Label(
    right,
    text="02  /  SCAN HISTORY",
    font=("Arial", 13, "bold"),
    bg=PANEL,
    fg=PURPLE
).pack(anchor="w", pady=(0, 15))

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=CARD,
    foreground=WHITE,
    fieldbackground=CARD,
    rowheight=31,
    borderwidth=0,
    font=("Arial", 9)
)

style.configure(
    "Treeview.Heading",
    background=PURPLE,
    foreground=WHITE,
    font=("Arial", 9, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[("selected", "#51417C")],
    foreground=[("selected", WHITE)]
)

history = ttk.Treeview(
    right,
    columns=("time", "message", "result"),
    show="headings",
    height=8
)

history.heading("time", text="TIME")
history.heading("message", text="MESSAGE")
history.heading("result", text="RESULT")

history.column("time", width=65, stretch=False)
history.column("message", width=140)
history.column("result", width=75, stretch=False)

history.pack(fill="both", expand=True)

history.tag_configure("spam", foreground=RED)
history.tag_configure("normal", foreground=GREEN)

# ==================================================
# QUICK TEST SECTION
# ==================================================

quick = tk.Frame(
    right,
    bg=PANEL
)

quick.pack(fill="x", pady=(22, 0))

tk.Label(
    quick,
    text="03  /  QUICK TEST MESSAGES",
    font=("Arial", 11, "bold"),
    bg=PANEL,
    fg=PURPLE
).pack(anchor="w", pady=(0, 10))

def insert_sample(text):

    message_box.delete("1.0", tk.END)
    message_box.insert("1.0", text)

samples = [
    ("NORMAL", "Hello, how are you? See you tomorrow."),
    ("NORMAL", "Please send me the class notes."),
    ("SPAM", "Congratulations! You won a free prize!"),
    ("SPAM", "Claim your free reward and cash now!")
]

for label, sample in samples:

    color = GREEN if label == "NORMAL" else RED

    row = tk.Frame(quick, bg=CARD, padx=9, pady=7)
    row.pack(fill="x", pady=3)

    tk.Label(
        row,
        text=label,
        bg=CARD,
        fg=color,
        font=("Arial", 8, "bold")
    ).pack(side="left", padx=(0, 8))

    tk.Button(
        row,
        text=sample,
        command=lambda x=sample: insert_sample(x),
        bg=CARD,
        fg=WHITE,
        activebackground="#41415A",
        activeforeground=WHITE,
        relief="flat",
        anchor="w",
        font=("Arial", 9),
        cursor="hand2"
    ).pack(side="left", fill="x", expand=True)

# ==================================================
# ANALYSIS FUNCTION
# ==================================================

def analyze_message():

    global total_scans, spam_scans, normal_scans

    message = message_box.get("1.0", tk.END).strip()

    if not message:
        messagebox.showwarning(
            "Empty Message",
            "Please enter an SMS message first."
        )
        return

    result, confidence = detector.predict(message)

    if result is None:
        messagebox.showwarning(
            "Invalid Message",
            "Please enter a message containing English words."
        )
        return

    total_scans += 1

    if result == "SPAM":

        spam_scans += 1
        color = RED
        risk = "HIGH RISK"

        result_title.config(
            text="SPAM DETECTED",
            fg=RED
        )

        result_description.config(
            text="Warning! This message may contain unwanted or suspicious content."
        )

    else:

        normal_scans += 1
        color = GREEN
        risk = "LOW RISK"

        result_title.config(
            text="NORMAL MESSAGE",
            fg=GREEN
        )

        result_description.config(
            text="This message appears more similar to a normal SMS."
        )

    risk_label.config(
        text="RISK LEVEL: " + risk,
        fg=color
    )

    confidence_label.config(
        text="CONFIDENCE SCORE: {:.1f}%".format(confidence)
    )

    progress_fill.configure(bg=color)
    progress_fill.place(
        x=0,
        y=0,
        relheight=1,
        relwidth=confidence / 100
    )

    total_label.config(text=str(total_scans))
    spam_label.config(text=str(spam_scans))
    normal_label.config(text=str(normal_scans))

    history.insert(
        "",
        0,
        values=(
            datetime.now().strftime("%H:%M:%S"),
            message[:25],
            result
        ),
        tags=("spam" if result == "SPAM" else "normal",)
    )

# ==================================================
# CLEAR FUNCTION
# ==================================================

def clear_message():

    message_box.delete("1.0", tk.END)

    result_title.config(
        text="WAITING FOR ANALYSIS",
        fg=WHITE
    )

    result_description.config(
        text="Your SMS classification will appear here."
    )

    risk_label.config(text="RISK LEVEL: --", fg=WHITE)

    confidence_label.config(
        text="CONFIDENCE SCORE: --",
        fg=LIGHT_PURPLE
    )

    progress_fill.place(
        x=0,
        y=0,
        relheight=1,
        relwidth=0
    )

# ==================================================
# ACTION BUTTONS
# ==================================================

buttons = tk.Frame(left, bg=PANEL)
buttons.pack(fill="x", pady=(0, 3))

tk.Button(
    buttons,
    text="▶  ANALYZE MESSAGE",
    command=analyze_message,
    bg=PURPLE,
    fg=WHITE,
    activebackground="#7040D8",
    activeforeground=WHITE,
    font=("Arial", 11, "bold"),
    relief="flat",
    padx=20,
    pady=13,
    cursor="hand2"
).pack(side="left", padx=(0, 10))

tk.Button(
    buttons,
    text="✕  CLEAR",
    command=clear_message,
    bg=CARD,
    fg=WHITE,
    activebackground="#41415A",
    activeforeground=WHITE,
    font=("Arial", 11, "bold"),
    relief="flat",
    padx=22,
    pady=13,
    cursor="hand2"
).pack(side="left")

# ==================================================
# FOOTER
# ==================================================

footer = tk.Frame(page, bg=BG)
footer.pack(fill="x", padx=35, pady=22)

tk.Label(
    footer,
    text="SPAM SMS FILTER  |  PYTHON PROJECT",
    font=("Arial", 9, "bold"),
    bg=BG,
    fg=GRAY
).pack(side="left")

tk.Label(
    footer,
    text="NAIVE BAYES CLASSIFICATION",
    font=("Arial", 9),
    bg=BG,
    fg=PURPLE
).pack(side="right")

# ==================================================
# START APPLICATION
# ==================================================

root.mainloop()
