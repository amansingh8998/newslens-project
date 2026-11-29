
import csv
import tkinter as tk
from tkinter import ttk, messagebox
from collections import Counter
from pathlib import Path

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


# -------------------- CONFIGURATION --------------------

analyzer = SentimentIntensityAnalyzer()

categories = {
    "Sports": ["cricket", "football", "match", "team", "game"],
    "Technology": ["smartphone", "artificial intelligence", "technology", "computer"],
    "Business": ["stock market", "profits", "business", "company"],
    "Politics": ["government", "policy", "election", "minister"],
    "Science": ["scientists", "planet", "research", "discovery"],
    "Weather": ["rainfall", "flooding", "weather", "storm"],
}

BG = "#101827"
SIDEBAR = "#0B1220"
CARD = "#1B2638"
ACCENT = "#4F8CFF"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"
GREEN = "#22C55E"
RED = "#EF4444"
YELLOW = "#FBBF24"


# -------------------- NEWS ANALYSIS --------------------

def analyze_sentiment(headline):
    scores = analyzer.polarity_scores(headline)
    score = scores["compound"]

    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    return "Neutral"


def categorize_news(headline):
    headline_lower = headline.lower()

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in headline_lower:
                return category

    return "General"


def load_news(file_path):
    news_items = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None or "headline" not in reader.fieldnames:
            raise ValueError('CSV must contain a "headline" column.')

        for row in reader:
            headline = (row.get("headline") or "").strip()

            if not headline:
                continue

            source = (row.get("source") or "Unknown").strip() or "Unknown"

            news_items.append({
                "headline": headline,
                "source": source,
                "category": categorize_news(headline),
                "sentiment": analyze_sentiment(headline),
            })

    return news_items


# -------------------- MAIN APPLICATION --------------------

class NewsLensApp:

    def __init__(self, root, news_items):
        self.root = root
        self.news_items = news_items
        self.filtered_news = news_items.copy()

        self.root.title("NewsLens | News Analyzer")
        self.root.geometry("1200x750")
        self.root.minsize(950, 600)
        self.root.configure(bg=BG)

        self.setup_styles()
        self.create_layout()
        self.update_dashboard()
        self.show_news(self.news_items)

    # -------------------- STYLES --------------------

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background=CARD,
            foreground=TEXT,
            fieldbackground=CARD,
            rowheight=38,
            borderwidth=0,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background=SIDEBAR,
            foreground=TEXT,
            font=("Segoe UI", 10, "bold"),
            padding=10
        )

        style.map(
            "Treeview",
            background=[("selected", ACCENT)],
            foreground=[("selected", "white")]
        )

        style.configure(
            "TCombobox",
            fieldbackground=CARD,
            background=CARD,
            foreground=TEXT,
            padding=8
        )

    # -------------------- LAYOUT --------------------

    def create_layout(self):
        self.main_frame = tk.Frame(self.root, bg=BG)
        self.main_frame.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = tk.Frame(
            self.main_frame,
            bg=SIDEBAR,
            width=220
        )
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="NEWSLENS",
            font=("Segoe UI", 22, "bold"),
            bg=SIDEBAR,
            fg=ACCENT
        ).pack(pady=(30, 5))

        tk.Label(
            self.sidebar,
            text="NEWS ANALYZER",
            font=("Segoe UI", 9),
            bg=SIDEBAR,
            fg=MUTED
        ).pack(pady=(0, 35))

        self.create_sidebar_button(
            "🏠  Dashboard",
            self.show_dashboard
        )

        self.create_sidebar_button(
            "📰  All News",
            self.show_all_news
        )

        self.create_sidebar_button(
            "📊  Statistics",
            self.show_statistics
        )

        self.create_sidebar_button(
            "🔄  Refresh",
            self.refresh_news
        )

        tk.Label(
            self.sidebar,
            text="Python Project\nCSV + VADER",
            bg=SIDEBAR,
            fg=MUTED,
            font=("Segoe UI", 9),
            justify="left"
        ).pack(side="bottom", pady=25)

        # Main content
        self.content = tk.Frame(self.main_frame, bg=BG)
        self.content.pack(
            side="left",
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        # Header
        header = tk.Frame(self.content, bg=BG)
        header.pack(fill="x", pady=(0, 20))

        tk.Label(
            header,
            text="News Dashboard",
            font=("Segoe UI", 24, "bold"),
            bg=BG,
            fg=TEXT
        ).pack(side="left")

        tk.Label(
            header,
            text="Analyze • Search • Discover",
            font=("Segoe UI", 10),
            bg=BG,
            fg=MUTED
        ).pack(side="right", pady=10)

        # Dashboard cards
        self.cards_frame = tk.Frame(self.content, bg=BG)
        self.cards_frame.pack(fill="x", pady=(0, 20))

        self.total_label = self.create_stat_card(
            self.cards_frame, "TOTAL NEWS", "0", ACCENT
        )

        self.category_label = self.create_stat_card(
            self.cards_frame, "CATEGORIES", "0", YELLOW
        )

        self.positive_label = self.create_stat_card(
            self.cards_frame, "POSITIVE", "0", GREEN
        )

        self.negative_label = self.create_stat_card(
            self.cards_frame, "NEGATIVE", "0", RED
        )

        # Search and filter
        search_frame = tk.Frame(self.content, bg=BG)
        search_frame.pack(fill="x", pady=(0, 15))

        self.search_entry = tk.Entry(
            search_frame,
            bg=CARD,
            fg=TEXT,
            insertbackground=TEXT,
            relief="flat",
            font=("Segoe UI", 11)
        )
        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=10,
            padx=(0, 10)
        )

        self.search_entry.insert(0, "Search news headlines...")
        self.search_entry.bind("<Return>", lambda event: self.search_news())

        self.create_button(
            search_frame,
            "Search",
            self.search_news
        ).pack(side="left", padx=(0, 10))

        self.category_var = tk.StringVar(value="All Categories")

        self.category_dropdown = ttk.Combobox(
            search_frame,
            textvariable=self.category_var,
            values=["All Categories"] + list(categories.keys()) + ["General"],
            state="readonly",
            width=18
        )
        self.category_dropdown.pack(side="left")
        self.category_dropdown.bind(
            "<<ComboboxSelected>>",
            lambda event: self.filter_category()
        )

        # News table
        table_frame = tk.Frame(self.content, bg=CARD)
        table_frame.pack(fill="both", expand=True)

        columns = ("headline", "source", "category", "sentiment")

        self.news_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        self.news_table.heading("headline", text="NEWS HEADLINE")
        self.news_table.heading("source", text="SOURCE")
        self.news_table.heading("category", text="CATEGORY")
        self.news_table.heading("sentiment", text="SENTIMENT")

        self.news_table.column("headline", width=480, minwidth=250)
        self.news_table.column("source", width=130)
        self.news_table.column("category", width=120)
        self.news_table.column("sentiment", width=110)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.news_table.yview
        )

        self.news_table.configure(yscrollcommand=scrollbar.set)

        self.news_table.pack(
            side="left",
            fill="both",
            expand=True
        )
        scrollbar.pack(side="right", fill="y")

        # Sentiment colors
        self.news_table.tag_configure(
            "Positive", foreground=GREEN
        )
        self.news_table.tag_configure(
            "Negative", foreground=RED
        )
        self.news_table.tag_configure(
            "Neutral", foreground=YELLOW
        )

        self.news_table.bind(
            "<Double-1>",
            self.show_selected_news
        )

        # Bottom status
        self.status_label = tk.Label(
            self.content,
            text="Ready",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 9)
        )
        self.status_label.pack(anchor="w", pady=(10, 0))

    # -------------------- UI HELPERS --------------------

    def create_sidebar_button(self, text, command):
        button = tk.Button(
            self.sidebar,
            text=text,
            command=command,
            bg=SIDEBAR,
            fg=TEXT,
            activebackground=CARD,
            activeforeground=ACCENT,
            relief="flat",
            anchor="w",
            font=("Segoe UI", 11),
            padx=25,
            pady=13,
            cursor="hand2"
        )
        button.pack(fill="x", padx=10, pady=3)

    def create_stat_card(self, parent, title, value, color):
        card = tk.Frame(parent, bg=CARD, height=100)
        card.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            bg=CARD,
            fg=MUTED,
            font=("Segoe UI", 9, "bold")
        ).pack(anchor="w", padx=15, pady=(15, 5))

        value_label = tk.Label(
            card,
            text=value,
            bg=CARD,
            fg=color,
            font=("Segoe UI", 23, "bold")
        )
        value_label.pack(anchor="w", padx=15)

        return value_label

    def create_button(self, parent, text, command):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=ACCENT,
            fg="white",
            activebackground="#3575E8",
            activeforeground="white",
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            padx=18,
            pady=8,
            cursor="hand2"
        )

    # -------------------- DISPLAY NEWS --------------------

    def show_news(self, news_items):
        self.filtered_news = news_items.copy()

        for row in self.news_table.get_children():
            self.news_table.delete(row)

        for item in news_items:
            self.news_table.insert(
                "",
                "end",
                values=(
                    item["headline"],
                    item["source"],
                    item["category"],
                    item["sentiment"]
                ),
                tags=(item["sentiment"],)
            )

        self.status_label.config(
            text=f"Showing {len(news_items)} news articles"
        )

    # -------------------- DASHBOARD --------------------

    def update_dashboard(self):
        category_counts = Counter(
            item["category"] for item in self.news_items
        )

        sentiment_counts = Counter(
            item["sentiment"] for item in self.news_items
        )

        self.total_label.config(text=str(len(self.news_items)))

        self.category_label.config(
            text=str(len(category_counts))
        )

        self.positive_label.config(
            text=str(sentiment_counts.get("Positive", 0))
        )

        self.negative_label.config(
            text=str(sentiment_counts.get("Negative", 0))
        )

    def show_dashboard(self):
        self.category_var.set("All Categories")
        self.search_entry.delete(0, "end")
        self.show_news(self.news_items)

    def show_all_news(self):
        self.category_var.set("All Categories")
        self.show_news(self.news_items)

    # -------------------- SEARCH --------------------

    def search_news(self):
        keyword = self.search_entry.get().strip()

        if not keyword or keyword == "Search news headlines...":
            messagebox.showwarning(
                "Search",
                "Please enter a keyword to search."
            )
            return

        matching = [
            item for item in self.news_items
            if keyword.lower() in item["headline"].lower()
        ]

        self.show_news(matching)

    # -------------------- CATEGORY FILTER --------------------

    def filter_category(self):
        selected = self.category_var.get()

        if selected == "All Categories":
            self.show_news(self.news_items)
            return

        matching = [
            item for item in self.news_items
            if item["category"] == selected
        ]

        self.show_news(matching)

    # -------------------- STATISTICS --------------------

    def show_statistics(self):
        category_counts = Counter(
            item["category"] for item in self.news_items
        )

        sentiment_counts = Counter(
            item["sentiment"] for item in self.news_items
        )

        details = "NEWS CATEGORY STATISTICS\n\n"

        for category, count in category_counts.items():
            details += f"{category}: {count}\n"

        details += "\nSENTIMENT STATISTICS\n\n"

        for sentiment, count in sentiment_counts.items():
            details += f"{sentiment}: {count}\n"

        messagebox.showinfo("NewsLens Statistics", details)

    # -------------------- SELECTED NEWS --------------------

    def show_selected_news(self, event=None):
        selected = self.news_table.selection()

        if not selected:
            return

        values = self.news_table.item(selected[0], "values")

        details = (
            f"Headline:\n{values[0]}\n\n"
            f"Source: {values[1]}\n"
            f"Category: {values[2]}\n"
            f"Sentiment: {values[3]}"
        )

        messagebox.showinfo("News Details", details)

    # -------------------- REFRESH --------------------

    def refresh_news(self):
        try:
            project_folder = Path(__file__).resolve().parent.parent
            file_path = project_folder / "data" / "news.csv"

            self.news_items = load_news(file_path)
            self.update_dashboard()
            self.show_dashboard()

            messagebox.showinfo(
                "Refresh",
                "News data refreshed successfully!"
            )

        except (OSError, UnicodeError, csv.Error, ValueError) as error:
            messagebox.showerror(
                "Refresh Error",
                str(error)
            )


# -------------------- RUN APPLICATION --------------------

def main():
    project_folder = Path(__file__).resolve().parent.parent
    file_path = project_folder / "data" / "news.csv"

    try:
        news_items = load_news(file_path)

    except FileNotFoundError:
        messagebox.showerror(
            "File Error",
            "data/news.csv was not found.\n"
            "Please check your project folder."
        )
        return

    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        messagebox.showerror(
            "CSV Error",
            str(error)
        )
        return

    if not news_items:
        messagebox.showwarning(
            "NewsLens",
            "No usable news headlines found in the CSV."
        )
        return

    root = tk.Tk()
    app = NewsLensApp(root, news_items)

    root.mainloop()


if __name__ == "__main__":
    main()
