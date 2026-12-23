
import tkinter as tk
from tkinter import ttk, messagebox
import math

# ================= COLORS =================

BG = "#F2F8F3"
WHITE = "#FFFFFF"
CARD = "#E7F1E9"
GREEN = "#5C9872"
DARK = "#294936"
MUTED = "#718477"
BORDER = "#D5E5D9"
COLORS = ["#77A98A", "#8AB9A0", "#A8C9AE", "#C5D9A8"]

# ================= SAMPLE DATA =================

customers = [
    [101, 22, 18, 85],
    [102, 35, 75, 20],
    [103, 28, 25, 90],
    [104, 45, 85, 15],
    [105, 21, 20, 78],
    [106, 40, 90, 25],
    [107, 32, 45, 55],
    [108, 29, 50, 60],
    [109, 50, 95, 10],
    [110, 24, 22, 92],
    [111, 38, 70, 30],
    [112, 27, 35, 75],
    [113, 44, 80, 18],
    [114, 31, 40, 65],
    [115, 23, 15, 88],
    [116, 42, 88, 22],
    [117, 36, 55, 48],
    [118, 26, 30, 80],
    [119, 48, 92, 12],
    [120, 33, 48, 58]
]

segments = []
centroids = []
cluster_names = []

# ================= K-MEANS =================

def distance(a, b):
    return math.sqrt(
        (a[0] - b[0]) ** 2 +
        (a[1] - b[1]) ** 2
    )


def kmeans(data, k=4, iterations=100):
    points = [
        [row[2] / 100, row[3] / 100]
        for row in data
    ]

    if len(points) < k:
        raise ValueError("Not enough customers for clustering.")

    # Deterministic initial centroids
    centers = [
        points[0],
        points[len(points) // 3],
        points[(2 * len(points)) // 3],
        points[-1]
    ]

    # Remove duplicate initial centers
    unique = []
    for point in centers:
        if point not in unique:
            unique.append(point)

    while len(unique) < k:
        candidate = max(
            points,
            key=lambda p: min(distance(p, c) for c in unique)
        )
        if candidate in unique:
            break
        unique.append(candidate)

    centers = unique[:k]

    for _ in range(iterations):
        groups = [[] for _ in range(k)]

        for point in points:
            nearest = min(
                range(k),
                key=lambda i: distance(point, centers[i])
            )
            groups[nearest].append(point)

        new_centers = []

        for i in range(k):
            if groups[i]:
                avg_x = sum(p[0] for p in groups[i]) / len(groups[i])
                avg_y = sum(p[1] for p in groups[i]) / len(groups[i])
                new_centers.append([avg_x, avg_y])
            else:
                new_centers.append(centers[i])

        if all(
            distance(centers[i], new_centers[i]) < 0.0001
            for i in range(k)
        ):
            centers = new_centers
            break

        centers = new_centers

    labels = [
        min(
            range(k),
            key=lambda i: distance(point, centers[i])
        )
        for point in points
    ]

    return labels, centers


# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Mall Customer Segmentation")
root.geometry("1120x820")
root.minsize(850, 650)
root.configure(bg=BG)

# ================= SCROLLABLE PAGE =================

main_canvas = tk.Canvas(root, bg=BG, highlightthickness=0)
scrollbar = ttk.Scrollbar(
    root, orient="vertical", command=main_canvas.yview
)

main_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

main_canvas.configure(yscrollcommand=scrollbar.set)

page = tk.Frame(main_canvas, bg=BG)
page_id = main_canvas.create_window(
    (0, 0), window=page, anchor="nw"
)


def update_scroll(event=None):
    main_canvas.configure(scrollregion=main_canvas.bbox("all"))


def resize_page(event):
    main_canvas.itemconfig(page_id, width=event.width)


page.bind("<Configure>", update_scroll)
main_canvas.bind("<Configure>", resize_page)


def mouse_scroll(event):
    main_canvas.yview_scroll(
        int(-1 * (event.delta / 120)), "units"
    )


main_canvas.bind_all("<MouseWheel>", mouse_scroll)


# ================= HELPER FUNCTIONS =================

def make_card(parent, title):
    frame = tk.Frame(
        parent,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    tk.Label(
        frame,
        text=title,
        bg=WHITE,
        fg=DARK,
        font=("Segoe UI", 12, "bold")
    ).pack(anchor="w", padx=16, pady=(14, 8))
    return frame


def make_button(parent, text, command):
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=GREEN,
        fg="white",
        activebackground="#477E5C",
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=16,
        pady=9
    )


# ================= HEADER =================

header = tk.Frame(page, bg=GREEN, height=145)
header.pack(fill="x", padx=20, pady=(20, 15))
header.pack_propagate(False)

tk.Label(
    header,
    text="MALL CUSTOMER SEGMENTATION",
    bg=GREEN,
    fg="white",
    font=("Segoe UI", 23, "bold")
).pack(anchor="w", padx=25, pady=(24, 5))

tk.Label(
    header,
    text="Understand customer behavior using K-Means Clustering",
    bg=GREEN,
    fg="#EAF5ED",
    font=("Segoe UI", 11)
).pack(anchor="w", padx=27)

# ================= STATISTICS =================

stats = tk.Frame(page, bg=BG)
stats.pack(fill="x", padx=20, pady=5)

stat_values = []

for title in ["TOTAL CUSTOMERS", "TOTAL SEGMENTS", "AVG. INCOME", "AVG. SPENDING"]:
    box = tk.Frame(
        stats,
        bg=WHITE,
        highlightbackground=BORDER,
        highlightthickness=1
    )
    box.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        box,
        text=title,
        bg=WHITE,
        fg=MUTED,
        font=("Segoe UI", 9, "bold")
    ).pack(anchor="w", padx=13, pady=(12, 4))

    value = tk.Label(
        box,
        text="--",
        bg=WHITE,
        fg=GREEN,
        font=("Segoe UI", 20, "bold")
    )
    value.pack(anchor="w", padx=13, pady=(0, 12))
    stat_values.append(value)


# ================= CUSTOMER INPUT =================

input_card = make_card(page, "ADD NEW CUSTOMER")
input_card.pack(fill="x", padx=25, pady=12)

input_area = tk.Frame(input_card, bg=WHITE)
input_area.pack(fill="x", padx=15, pady=10)

fields = {}

field_info = [
    ("Customer ID", "121"),
    ("Age", "25"),
    ("Annual Income ($K)", "60"),
    ("Spending Score (1-100)", "70")
]

for i, (label, default) in enumerate(field_info):
    col = tk.Frame(input_area, bg=WHITE)
    col.grid(row=0, column=i, padx=8, sticky="ew")
    input_area.grid_columnconfigure(i, weight=1)

    tk.Label(
        col,
        text=label,
        bg=WHITE,
        fg=MUTED,
        font=("Segoe UI", 9, "bold")
    ).pack(anchor="w")

    entry = tk.Entry(
        col,
        bg=BG,
        fg=DARK,
        insertbackground=DARK,
        relief="flat",
        font=("Segoe UI", 11),
        highlightthickness=1,
        highlightbackground=BORDER
    )
    entry.pack(fill="x", ipady=8, pady=6)
    entry.insert(0, default)
    fields[label] = entry


# ================= TABLE =================

table_card = make_card(page, "CUSTOMER DATABASE")
table_card.pack(fill="x", padx=25, pady=10)

table_frame = tk.Frame(table_card, bg=WHITE)
table_frame.pack(fill="x", padx=15, pady=10)

columns = ("id", "age", "income", "score", "segment")

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=9
)

headings = [
    ("id", "Customer ID"),
    ("age", "Age"),
    ("income", "Annual Income ($K)"),
    ("score", "Spending Score"),
    ("segment", "Customer Segment")
]

for col, title in headings:
    tree.heading(col, text=title)
    tree.column(col, anchor="center", width=150)

tree.pack(side="left", fill="x", expand=True)

table_scroll = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=tree.yview
)
tree.configure(yscrollcommand=table_scroll.set)
table_scroll.pack(side="right", fill="y")


# ================= CHART =================

chart_card = make_card(page, "CUSTOMER SEGMENTATION CHART")
chart_card.pack(fill="x", padx=25, pady=10)

chart = tk.Canvas(
    chart_card,
    height=300,
    bg=WHITE,
    highlightthickness=0
)
chart.pack(fill="x", padx=15, pady=10)


# ================= ANALYSIS =================

analysis_card = make_card(page, "SEGMENT ANALYSIS")
analysis_card.pack(fill="x", padx=25, pady=10)

analysis_area = tk.Frame(analysis_card, bg=WHITE)
analysis_area.pack(fill="x", padx=15, pady=10)

analysis_text = tk.Label(
    analysis_area,
    text="Click 'Run K-Means Analysis' to see customer insights.",
    bg=WHITE,
    fg=MUTED,
    font=("Segoe UI", 11),
    justify="left",
    anchor="w",
    wraplength=900
)
analysis_text.pack(fill="x", pady=8)


# ================= SEGMENT SUMMARY =================

summary_card = make_card(page, "SEGMENT SUMMARY")
summary_card.pack(fill="x", padx=25, pady=10)

summary_area = tk.Frame(summary_card, bg=WHITE)
summary_area.pack(fill="x", padx=15, pady=10)

summary_labels = []

for i in range(4):
    label = tk.Label(
        summary_area,
        text="Segment " + str(i + 1) + ": Waiting for analysis",
        bg=CARD,
        fg=DARK,
        font=("Segoe UI", 10, "bold"),
        padx=12,
        pady=12,
        anchor="w"
    )
    label.pack(fill="x", pady=4)
    summary_labels.append(label)


# ================= BUTTON ACTIONS =================

def add_customer():
    try:
        customer_id = int(fields["Customer ID"].get())
        age = int(fields["Age"].get())
        income = float(fields["Annual Income ($K)"].get())
        score = int(fields["Spending Score (1-100)"].get())

        if any(row[0] == customer_id for row in customers):
            messagebox.showerror("Invalid ID", "Customer ID already exists.")
            return

        if not 1 <= age <= 100:
            raise ValueError("Age must be between 1 and 100.")

        if income <= 0:
            raise ValueError("Income must be greater than zero.")

        if not 1 <= score <= 100:
            raise ValueError("Spending Score must be between 1 and 100.")

        customers.append([customer_id, age, income, score])

        refresh_table()

        messagebox.showinfo(
            "Success",
            "New customer added successfully!"
        )

        fields["Customer ID"].delete(0, tk.END)
        fields["Customer ID"].insert(0, str(customer_id + 1))

    except ValueError as error:
        messagebox.showerror(
            "Invalid Input",
            "Please enter valid customer information.\n" + str(error)
        )


def refresh_table(labels=None):
    for item in tree.get_children():
        tree.delete(item)

    for i, row in enumerate(customers):
        segment = "Not analyzed"

        if labels is not None:
            segment = cluster_names[labels[i]]

        tree.insert(
            "",
            "end",
            values=(
                row[0],
                row[1],
                f"{row[2]:.1f}",
                row[3],
                segment
            )
        )


# ================= CLUSTER LABELS =================

def get_cluster_names(labels):
    groups = [[] for _ in range(4)]

    for i, label in enumerate(labels):
        groups[label].append(customers[i])

    averages = []

    for group in groups:
        if group:
            avg_income = sum(x[2] for x in group) / len(group)
            avg_score = sum(x[3] for x in group) / len(group)
        else:
            avg_income = 0
            avg_score = 0

        averages.append((avg_income, avg_score))

    names = []

    for income, score in averages:
        if income >= 55 and score >= 55:
            name = "Premium Customers"
        elif score >= 55:
            name = "Enthusiastic Spenders"
        elif income >= 55:
            name = "Careful Customers"
        else:
            name = "Budget Customers"

        names.append(name)

    return names, groups


# ================= DRAW CHART =================

def draw_chart(labels, centers):
    chart.delete("all")

    width = max(chart.winfo_width(), 650)
    height = 300

    left, right = 65, width - 30
    top, bottom = 25, 240

    chart.create_line(
        left, bottom, right, bottom,
        fill=BORDER, width=2
    )
    chart.create_line(
        left, top, left, bottom,
        fill=BORDER, width=2
    )

    chart.create_text(
        (left + right) / 2,
        275,
        text="Annual Income ($K)",
        fill=DARK,
        font=("Segoe UI", 10, "bold")
    )

    chart.create_text(
        18, 130,
        text="Spending",
        angle=90,
        fill=DARK,
        font=("Segoe UI", 9, "bold")
    )

    for value in [0, 25, 50, 75, 100]:
        x = left + (right - left) * value / 100
        y = bottom - (bottom - top) * value / 100

        chart.create_line(
            x, top, x, bottom,
            fill="#EDF3EE",
            dash=(2, 4)
        )
        chart.create_line(
            left, y, right, y,
            fill="#EDF3EE",
            dash=(2, 4)
        )

        chart.create_text(
            x, bottom + 12,
            text=str(value),
            fill=MUTED,
            font=("Segoe UI", 8)
        )

        chart.create_text(
            left - 18, y,
            text=str(value),
            fill=MUTED,
            font=("Segoe UI", 8)
        )

    for i, customer in enumerate(customers):
        x_value = customer[2] / 100
        y_value = customer[3] / 100

        x = left + x_value * (right - left)
        y = bottom - y_value * (bottom - top)

        color = COLORS[labels[i]]

        chart.create_oval(
            x - 6, y - 6,
            x + 6, y + 6,
            fill=color,
            outline=GREEN,
            width=1
        )

    for i, center in enumerate(centers):
        x = left + center[0] * (right - left)
        y = bottom - center[1] * (bottom - top)

        chart.create_text(
            x, y,
            text="X",
            fill=DARK,
            font=("Segoe UI", 16, "bold")
        )


# ================= RUN ANALYSIS =================

def run_analysis():
    global segments, centroids, cluster_names

    try:
        labels, centers = kmeans(customers)

        names, groups = get_cluster_names(labels)

        segments = labels
        centroids = centers
        cluster_names = names

        refresh_table(labels)
        draw_chart(labels, centers)

        total = len(customers)
        avg_income = sum(x[2] for x in customers) / total
        avg_score = sum(x[3] for x in customers) / total

        stat_values[0].config(text=str(total))
        stat_values[1].config(text="4")
        stat_values[2].config(text=f"${avg_income:.1f}K")
        stat_values[3].config(text=f"{avg_score:.1f}")

        for i, group in enumerate(groups):
            if group:
                income = sum(x[2] for x in group) / len(group)
                score = sum(x[3] for x in group) / len(group)

                summary_labels[i].config(
                    text=(
                        f"{names[i]}  |  "
                        f"Customers: {len(group)}  |  "
                        f"Avg Income: ${income:.1f}K  |  "
                        f"Avg Spending: {score:.1f}"
                    )
                )
            else:
                summary_labels[i].config(
                    text=f"{names[i]} | No customers in this cluster"
                )

        analysis_text.config(
            text=(
                "K-Means analysis completed successfully!\n\n"
                f"Total customers analyzed: {total}\n"
                "Number of clusters: 4\n"
                "Features used: Annual Income and Spending Score\n\n"
                "Business Insight:\n"
                "The mall can use these customer groups to create "
                "different marketing campaigns, special offers and "
                "loyalty programs.\n\n"
                "Note: Age is stored in the database but is not used "
                "by the current clustering algorithm."
            ),
            fg=DARK
        )

    except Exception as error:
        messagebox.showerror(
            "Analysis Error",
            str(error)
        )


# ================= ACTION BUTTONS =================

button_area = tk.Frame(page, bg=BG)
button_area.pack(fill="x", padx=25, pady=15)

make_button(
    button_area,
    "＋ Add Customer",
    add_customer
).pack(side="left", padx=5)

make_button(
    button_area,
    "Run K-Means Analysis",
    run_analysis
).pack(side="left", padx=5)

tk.Button(
    button_area,
    text="Refresh Table",
    command=refresh_table,
    bg=CARD,
    fg=DARK,
    relief="flat",
    font=("Segoe UI", 10, "bold"),
    padx=15,
    pady=9,
    cursor="hand2"
).pack(side="left", padx=5)


# ================= FOOTER =================

footer = tk.Frame(page, bg=GREEN, height=55)
footer.pack(fill="x", padx=20, pady=(10, 20))

tk.Label(
    footer,
    text="MALL CUSTOMER SEGMENTATION  |  K-MEANS MACHINE LEARNING PROJECT",
    bg=GREEN,
    fg="white",
    font=("Segoe UI", 9, "bold")
).pack(pady=18)


# ================= TABLE STYLE =================

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=WHITE,
    foreground=DARK,
    fieldbackground=WHITE,
    rowheight=30,
    font=("Segoe UI", 9)
)

style.configure(
    "Treeview.Heading",
    background=CARD,
    foreground=DARK,
    font=("Segoe UI", 9, "bold"),
    relief="flat"
)

style.map(
    "Treeview",
    background=[("selected", "#CDE3D2")],
    foreground=[("selected", DARK)]
)

# ================= START =================

refresh_table()

for value in stat_values:
    value.config(text="--")

root.mainloop()
