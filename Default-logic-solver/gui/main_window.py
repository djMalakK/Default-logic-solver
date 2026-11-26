import tkinter as tk
from tkinter import messagebox, filedialog
from app.controller import build_theory
from core.theory_file_manager import TheoryFileManager
from app.controller import (
    check_consistency as controller_check_consistency,
    generate_extensions as controller_generate_extensions,
    check_skeptical_consequence as controller_check_skeptical_consequence,
    check_credulous_consequence as controller_check_credulous_consequence,)
BACKGROUND = "#F7F6F2"
SIDEBAR = "#EEEAF7"
WHITE = "#FFFFFF"
PURPLE = "#9B8BC7"
LIGHT_PURPLE = "#E9E4F5"
TEXT = "#353447"
GRAY = "#858397"
GREEN = "#7BA67B"
RED = "#C05B5B"
INPUT_BG = "#FAF9FC"

window = tk.Tk()
window.title("Default Logic Solver")
window.geometry("1200x850")
window.minsize(950, 650)
window.config(bg=BACKGROUND)


formula_rows = []
default_rows = []




sidebar = tk.Frame(window, bg=SIDEBAR, width=220)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

logo = tk.Label(sidebar,text="✦ DLS",font=("Segoe UI", 22, "bold"),bg=SIDEBAR,fg=PURPLE)
logo.pack(anchor="w", padx=25, pady=(30, 5))

subtitle = tk.Label(sidebar,text="DEFAULT LOGIC SOLVER",font=("Segoe UI", 8, "bold"),bg=SIDEBAR,fg=GRAY)
subtitle.pack(anchor="w", padx=25, pady=(0, 30))
stats_frame = tk.Frame(sidebar, bg=SIDEBAR)
stats_frame.pack(fill="x", padx=25, pady=40)

def create_stat(label_text, value="0", font_size=18):
    tk.Label(stats_frame,text=label_text,font=("Segoe UI", 9, "bold"),bg=SIDEBAR,fg=GRAY).pack(anchor="w")
    label = tk.Label(stats_frame,text=value,font=("Segoe UI", font_size, "bold"),bg=SIDEBAR,fg=TEXT)
    label.pack(anchor="w", pady=(0, 20))
    return label

facts_label = create_stat("FACTS")
rules_label = create_stat("RULES")
extensions_label = create_stat("EXTENSIONS")
status_label = create_stat("STATUS", "Ready", 11)
status_label.config(fg=GREEN)


main_area = tk.Frame(window, bg=BACKGROUND)
main_area.pack(side="left", fill="both", expand=True)
canvas = tk.Canvas(
    main_area,
    bg=BACKGROUND,
    highlightthickness=0)
canvas.pack(side="left", fill="both", expand=True)

scrollbar = tk.Scrollbar(
    main_area,
    orient="vertical",
    command=canvas.yview)
scrollbar.pack(side="right", fill="y")
canvas.config(yscrollcommand=scrollbar.set)

content = tk.Frame(canvas, bg=BACKGROUND)
content_window = canvas.create_window(
    (0, 0),
    window=content,
    anchor="nw")
def update_scroll_region(event=None):
    canvas.config(scrollregion=canvas.bbox("all"))
def resize_content(event):
    canvas.itemconfig(content_window, width=event.width)
def mouse_scroll(event):
    canvas.yview_scroll(int(-event.delta / 120), "units")
content.bind("<Configure>", update_scroll_region)
canvas.bind("<Configure>", resize_content)
canvas.bind_all("<MouseWheel>", mouse_scroll)

header = tk.Frame(content, bg=BACKGROUND)
header.pack(fill="x", padx=30, pady=25)
header_title = tk.Label(
    header,text="Dashboard",font=("Segoe UI", 23, "bold"),
    bg=BACKGROUND,
    fg=TEXT)
header_title.pack(anchor="w")
header_description = tk.Label(
    header, text="Build and manage your default logic theory", font=("Segoe UI", 10),
    bg=BACKGROUND,
    fg=GRAY)
header_description.pack(anchor="w")
header_buttons = tk.Frame(header, bg=BACKGROUND)
header_buttons.pack(anchor="e", pady=12)

def show_result(message):
    result_box.delete("1.0", tk.END)
    result_box.insert("1.0", message)

def update_stats(event=None):
    facts = sum(
        1 for _, entry in formula_rows
        if entry.get().strip())
    rules = len(default_rows)
    facts_label.config(text=str(facts))
    rules_label.config(text=str(rules))

def get_world_texts():
    return [ entry.get().strip()
        for _, entry in formula_rows
        if entry.get().strip()]

def get_default_rows():
    rows = []
    for row in default_rows:
        rows.append((   row["prerequisite"].get().strip(),
            row["justifications"].get().strip(),
            row["conclusion"].get().strip()))
    return rows

def add_formula(value=""):
    formula_row = tk.Frame(world_list, bg=WHITE)
    formula_row.pack(fill="x", pady=4)
    formula_entry = tk.Entry( formula_row, font=("Consolas", 10),bg=INPUT_BG, fg=TEXT, relief="flat")
    formula_entry.pack(side="left", fill="x", expand=True, ipady=7)
    if value:
        formula_entry.insert(0, value)
    formula_entry.bind("<KeyRelease>", update_stats)

    def remove_formula():
        if (formula_row, formula_entry) in formula_rows:
            formula_rows.remove((formula_row, formula_entry))
        formula_row.destroy()
        update_stats()

    tk.Button(formula_row,text="Remove",
        font=("Segoe UI", 8), bg=WHITE,   fg=GRAY,relief="flat",
        command=remove_formula ).pack(side="left", padx=5)
    formula_rows.append((formula_row, formula_entry))
    update_stats()

def renumber_defaults():
    for number, row in enumerate(default_rows, start=1):
        row["title"].config(text=f"Default D{number}")

def add_default(prerequisite="", justifications="", consequent=""):
    default_card = tk.Frame(defaults_list,bg=INPUT_BG,padx=10,pady=10 )
    default_card.pack(fill="x", pady=5)
    title_label = tk.Label(default_card,text="",font=("Segoe UI", 9, "bold"),bg=INPUT_BG,fg=PURPLE)
    title_label.pack(anchor="w")
    fields = tk.Frame(default_card,bg=INPUT_BG)
    fields.pack(fill="x", pady=5)
    def create_default_field(label_text, initial_value):
        tk.Label(fields,text=label_text,width=14,anchor="w",bg=INPUT_BG,fg=TEXT).pack(anchor="w")
        entry = tk.Entry(fields,font=("Consolas", 10),bg=WHITE,relief="flat")
        entry.pack(fill="x", ipady=5, pady=(2, 6))
        entry.insert(0, initial_value)
        return entry
    prerequisite_entry = create_default_field( "Prerequisite", prerequisite )
    justifications_entry = create_default_field("Justifications", justifications)
    consequent_entry = create_default_field("Consequent", consequent)
    row_data = {
        "card": default_card,
        "title": title_label,
        "prerequisite": prerequisite_entry,
        "justifications": justifications_entry,
        "conclusion": consequent_entry  }
    def remove_default():
        if row_data in default_rows:
            default_rows.remove(row_data)
        default_card.destroy()
        renumber_defaults()
        update_stats()

    tk.Button(default_card,text="Remove Default",font=("Segoe UI", 8),bg=INPUT_BG,fg=GRAY, relief="flat",
        command=remove_default).pack(anchor="e")
    default_rows.append(row_data)
    renumber_defaults()
    update_stats()

def clear_theory():
    for formula_row, _ in formula_rows[:]:
        formula_row.destroy()
    formula_rows.clear()
    for default_row in default_rows[:]:
        default_row["card"].destroy()
    default_rows.clear()
    query_entry.delete(0, tk.END)
    extensions_label.config(text="0")
    status_label.config(text="Ready", fg=GREEN)
    update_stats()
def new_theory():
    answer = messagebox.askyesno(
        "New Theory",
        "Do you want to clear the current theory?" )
    if answer:
        clear_theory()
        show_result("New empty theory. Add formulas to W and defaults to D.")

EXAMPLES = {
    "01 Bird flies (simple default)": {
        "world": ["Bird(Tweety)"],
        "defaults": [("Bird(x)", "CanFly(x)", "CanFly(x)")],
        "query": "CanFly(Tweety)"
    },
    "02 Penguin exception (negation)": {
        "world": ["Bird(x)", "Penguin(x) -> Bird(x)", "Penguin(Tweety)"],
        "defaults": [
            ("Bird(x)", "CanFly(x) & ~Penguin(x)", "CanFly(x)"),
            ("Penguin(x)", "~CanFly(x)", "~CanFly(x)")
        ],
        "query": "~CanFly(Tweety)"
    },
    "03 Two birds (Tweety and Polly)": {
        "world": ["Bird(Tweety)", "Bird(Polly)", "Penguin(Polly)"],
        "defaults": [("Bird(x)", "CanFly(x) & ~Penguin(x)", "CanFly(x)")],
        "query": "CanFly(Tweety)"
    },
    "04 Default blocked by a fact": {
        "world": ["Bird(Tweety)", "~CanFly(Tweety)"],
        "defaults": [("Bird(x)", "CanFly(x)", "CanFly(x)")],
        "query": "CanFly(Tweety)"
    },
    "05 Nixon diamond (2 extensions)": {
        "world": ["Quaker(Nixon)", "Republican(Nixon)"],
        "defaults": [
            ("Quaker(x)", "Pacifist(x)", "Pacifist(x)"),
            ("Republican(x)", "~Pacifist(x)", "~Pacifist(x)")
        ],
        "query": "Pacifist(Nixon)"
    },
    "06 Three extensions": {
        "world": ["A", "~(B & C)", "~(B & D)", "~(C & D)"],
        "defaults": [
            ("A", "B", "B"),
            ("A", "C", "C"),
            ("A", "D", "D")
        ],
        "query": "B | C | D"
    },
    "07 Chain of defaults": {
        "world": ["A"],
        "defaults": [("A", "B", "B"), ("B", "C", "C")],
        "query": "C"
    },
    "08 Negative prerequisite": {
        "world": ["~Raining"],
        "defaults": [("~Raining", "Walk", "Walk")],
        "query": "Walk"
    },
    "09 No prerequisite (empty)": {
        "world": [],
        "defaults": [("", "Normal", "Normal")],
        "query": "Normal"
    },
    "10 Several justifications": {
        "world": ["Student(Ali)"],
        "defaults": [("Student(x)", "Young(x), ~Works(x)", "Discount(x)")],
        "query": "Discount(Ali)"
    },
    "11 Prerequisite not entailed": {
        "world": ["A | B"],
        "defaults": [("A", "C", "C")],
        "query": "C"
    },
    "12 Redundant default": {
        "world": ["A"],
        "defaults": [("A", "B", "A")],
        "query": "A"
    },
    "13 No extension (A : ~B / B)": {
        "world": ["A"],
        "defaults": [("A", "~B", "B")],
        "query": "B"
    },
    "14 Inconsistent world": {
        "world": ["A", "~A"],
        "defaults": [("A", "B", "B")],
        "query": "B"
    },
    "15 Justification contradicts world": {
        "world": ["A", "~B"],
        "defaults": [("A", "B", "B")],
        "query": "B"
    }
}
def load_example(name):
    example = EXAMPLES[name]
    clear_theory()
    for formula in example["world"]:
        add_formula(formula)
    for prerequisite, justifications, conclusion in example["defaults"]:
        add_default(prerequisite, justifications, conclusion)
    query_entry.insert(0, example["query"])
    show_result(
        f"EXAMPLE LOADED: {name}\n\n"
        "Use Check Consistency or Generate Extensions to test it." )
examples_menu = tk.Menu(window, tearoff=0)
for example_name in EXAMPLES:
    examples_menu.add_command(
        label=example_name,
        command=lambda name=example_name: load_example(name) )
def show_examples_menu():
    examples_menu.tk_popup(
        examples_button.winfo_rootx(),
        examples_button.winfo_rooty() + examples_button.winfo_height() )
def save_theory():
    path = filedialog.asksaveasfilename(
        defaultextension=".json",
        filetypes=[("Theory files", "*.json")] )
    if not path:
        return
    try:
        theory = build_theory(get_world_texts(), get_default_rows())
        TheoryFileManager().save_theory(theory, path)
        show_result("Theory saved:\n" + path)
    except ValueError as error:
        messagebox.showerror("Invalid Theory", str(error))
def open_theory():
    path = filedialog.askopenfilename(
        filetypes=[("Theory files", "*.json")])
    if not path:
        return
    try:
        theory = TheoryFileManager().load_theory(path)
    except (ValueError, KeyError, OSError):
        messagebox.showerror("Open", "This file is not a valid theory file.")
        return
    clear_theory()
    for formula in theory.world:
        add_formula(str(formula))
    for default in theory.defaults:
        add_default(
            str(default.prerequisite),
            ", ".join(str(j) for j in default.justifications),
            str(default.conclusion)  )
    show_result("Theory loaded:\n" + path)

def check_consistency():
    try:
        result = controller_check_consistency(get_world_texts())
        if result:
            show_result(
                "CONSISTENCY CHECK\n\n"
                "World (W) is CONSISTENT.\n\n"
                "At least one interpretation satisfies all formulas.")
            status_label.config(text="Consistent", fg=GREEN)
        else:
            show_result(
                "CONSISTENCY CHECK\n\n"
                "World (W) is INCONSISTENT.\n\n"
                "No interpretation satisfies all formulas." )
            status_label.config(text="Inconsistent", fg=RED)
    except ValueError as error:
        messagebox.showerror("Invalid Formula", str(error))
        status_label.config(text="Input error", fg=RED)

def generate_extensions():
    update_stats()
    try:
        extensions = controller_generate_extensions(
            get_world_texts(),
            get_default_rows())
        extensions_label.config(text=str(len(extensions)))
        if not extensions:
            show_result(
                "EXTENSIONS\n\n"
                "No extension was found for this theory.\n"
                "Check whether World (W) is consistent and verify your defaults.")
            status_label.config(text="No extensions", fg=RED)
            return
        result_lines = [
            f"EXTENSIONS: {len(extensions)} found\n"
        ]
        for index, extension in enumerate(extensions, start=1):
            result_lines.append(f"\nExtension {index}:")

            if extension:
                for formula in extension:
                    result_lines.append(f"  • {formula}")
            else:
                result_lines.append("  (empty extension)")

        show_result("\n".join(result_lines))
        status_label.config(text="Extensions generated", fg=GREEN)

    except ValueError as error:
        extensions_label.config(text="0")
        messagebox.showerror("Invalid Theory", str(error))
        status_label.config(text="Input error", fg=RED)


def skeptical_query():
    try:
        query = query_entry.get().strip()
        result = controller_check_skeptical_consequence(
            get_world_texts(),
            get_default_rows(),
            query)

        if result:
            show_result(
                "SKEPTICAL CONSEQUENCE\n\n"
                f"Formula: {query}\n\n"
                "TRUE: the formula is entailed by every extension."
            )
            status_label.config(text="Skeptically entailed", fg=GREEN)

        else:
            show_result(
                "SKEPTICAL CONSEQUENCE\n\n"
                f"Formula: {query}\n\n"
                "FALSE: the formula is not entailed by every extension, "
                "or no extension exists." )
            status_label.config(text="Not skeptical", fg=RED)
    except ValueError as error:
        messagebox.showerror("Invalid Query or Theory", str(error))
        status_label.config(text="Input error", fg=RED)

def credulous_query():
    try:
        query = query_entry.get().strip()
        result = controller_check_credulous_consequence(
            get_world_texts(),
            get_default_rows(),
            query )
        if result:
            show_result(
                "CREDULOUS CONSEQUENCE\n\n"
                f"Formula: {query}\n\n"
                "TRUE: the formula is entailed by at least one extension."
            )
            status_label.config(text="Credulously entailed", fg=GREEN)

        else:
            show_result(
                "CREDULOUS CONSEQUENCE\n\n"
                f"Formula: {query}\n\n"
                "FALSE: no extension entails this formula, or no extension exists."
            )
            status_label.config(text="Not credulous", fg=RED)

    except ValueError as error:
        messagebox.showerror("Invalid Query or Theory", str(error))
        status_label.config(text="Input error", fg=RED)


welcome = tk.Frame(content, bg=LIGHT_PURPLE, padx=20, pady=18)
welcome.pack(fill="x", padx=30, pady=(0, 15))

tk.Label( welcome,text="Let's build your theory!",font=("Segoe UI", 16, "bold"), bg=LIGHT_PURPLE,fg=TEXT).pack(anchor="w")
tk.Label(welcome,text="Enter your world and defaults to start reasoning.",font=("Segoe UI", 10),bg=LIGHT_PURPLE,fg=GRAY).pack(anchor="w", pady=(4, 0))

input_cards = tk.Frame(content, bg=BACKGROUND)
input_cards.pack(fill="x", padx=30, pady=5)
input_cards.grid_columnconfigure(0, weight=1)
input_cards.grid_columnconfigure(1, weight=1)

world_card = tk.Frame(input_cards, bg=WHITE, padx=15, pady=15)
world_card.grid(row=0, column=0, sticky="nsew", padx=(0, 8))

tk.Label(world_card,text="01  World (W)",font=("Segoe UI", 12, "bold"),bg=WHITE,fg=TEXT).pack(anchor="w")
tk.Label( world_card,text="Enter the formulas of your world.",font=("Segoe UI", 9),bg=WHITE,fg=GRAY).pack(anchor="w", pady=5)
world_list = tk.Frame(world_card, bg=WHITE)
world_list.pack(fill="x")
tk.Button(world_card,text="+ Add Formula",command=add_formula,bg=LIGHT_PURPLE,fg=TEXT,relief="flat",padx=10,pady=7).pack(anchor="w", pady=(10, 0))

defaults_card = tk.Frame(input_cards, bg=WHITE, padx=15, pady=15)
defaults_card.grid(row=0, column=1, sticky="nsew", padx=(8, 0))
tk.Label(defaults_card,text="02  Defaults (D)",font=("Segoe UI", 12, "bold"),bg=WHITE,fg=TEXT).pack(anchor="w")
tk.Label(defaults_card,text="Add prerequisite, justifications and consequent.",font=("Segoe UI", 9),bg=WHITE,fg=GRAY).pack(anchor="w", pady=5)

defaults_list = tk.Frame(defaults_card, bg=WHITE)
defaults_list.pack(fill="x")
tk.Button(defaults_card,text="+ Add Default",command=add_default,bg=LIGHT_PURPLE,fg=TEXT,relief="flat",padx=10,pady=7).pack(anchor="w", pady=(10, 0))

reasoning_card = tk.Frame(content, bg=WHITE, padx=18, pady=15)
reasoning_card.pack(fill="x", padx=30, pady=15)
tk.Label(reasoning_card,text="03  Reasoning",font=("Segoe UI", 13, "bold"),bg=WHITE, fg=TEXT).pack(anchor="w")

tk.Label(
    reasoning_card,
    text="Check your world or generate its extensions",
    font=("Segoe UI", 9),bg=WHITE,fg=GRAY).pack(anchor="w", pady=5)
reasoning_buttons = tk.Frame(reasoning_card, bg=WHITE)
reasoning_buttons.pack(fill="x", pady=5)

tk.Button(reasoning_buttons,text="Check Consistency",command=check_consistency,bg=LIGHT_PURPLE,fg=TEXT,relief="flat",padx=12,pady=9).pack(side="left", padx=(0, 8))
tk.Button(reasoning_buttons,text="Generate Extensions",command=generate_extensions,bg=PURPLE,fg=WHITE,relief="flat",padx=12,pady=9).pack(side="left")

query_card = tk.Frame(content, bg=WHITE, padx=18, pady=15)
query_card.pack(fill="x", padx=30, pady=(0, 15))
tk.Label(query_card,text="04  Consequence Query",font=("Segoe UI", 13, "bold"),bg=WHITE,fg=TEXT).pack(anchor="w")
tk.Label(query_card,text="Enter a formula to check its consequences.",font=("Segoe UI", 9),bg=WHITE,fg=GRAY).pack(anchor="w", pady=5)
query_entry = tk.Entry(query_card,font=("Consolas", 10),bg=INPUT_BG,fg=TEXT,relief="flat")
query_entry.pack(fill="x", ipady=8, pady=5)
query_buttons = tk.Frame(query_card, bg=WHITE)
query_buttons.pack(fill="x", pady=5)

tk.Button(query_buttons,text="Skeptical Consequence",command=skeptical_query,bg=LIGHT_PURPLE, fg=TEXT,relief="flat",padx=10,pady=8).pack(side="left", padx=(0, 8))
tk.Button(query_buttons,text="Credulous Consequence",command=credulous_query,bg=LIGHT_PURPLE,fg=TEXT,relief="flat",padx=10,pady=8).pack(side="left")

results_card = tk.Frame(content, bg=WHITE, padx=18, pady=15)
results_card.pack(fill="both", expand=True, padx=30, pady=(0, 30))
tk.Label(results_card, text="05  Results",font=("Segoe UI", 14, "bold"),bg=WHITE,fg=TEXT).pack(anchor="w")

result_box = tk.Text(results_card, height=10,font=("Consolas", 10),bg=INPUT_BG, fg=TEXT, relief="flat",wrap="word")
result_box.pack(fill="both", expand=True, pady=10)

show_result(
    "Welcome to Default Logic Solver!\n\n"
    "Add formulas to World (W) and rules to Defaults (D).\n"
    "Use Check Consistency, Generate Extensions, or the consequence query buttons.")


tk.Button(
    header_buttons,
    text="+ New",
    command=new_theory,bg=PURPLE,fg=WHITE,relief="flat",padx=12,pady=7).pack(side="left", padx=3)

tk.Button(
    header_buttons,
    text="Open",
    command=open_theory,bg=WHITE, fg=TEXT,relief="flat",padx=12,pady=7).pack(side="left", padx=3)

tk.Button(
    header_buttons,
    text="Save",
    command=save_theory,bg=WHITE,fg=TEXT,relief="flat",padx=12,pady=7).pack(side="left", padx=3)
examples_button = tk.Button(
    header_buttons,
    text="Examples ▾",
    command=show_examples_menu,bg=WHITE,fg=TEXT,relief="flat",padx=12,pady=7)
examples_button.pack(side="left", padx=3)
window.mainloop()