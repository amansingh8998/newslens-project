import csv
from collections import Counter
from pathlib import Path

from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer


# Create the sentiment analyzer once so we can reuse it.
analyzer = SentimentIntensityAnalyzer()


# Keywords used to identify each news category.
categories = {
    "Sports": ["cricket", "football", "match", "team", "game"],
    "Technology": ["smartphone", "artificial intelligence", "technology", "computer"],
    "Business": ["stock market", "profits", "business", "company"],
    "Politics": ["government", "policy", "election", "minister"],
    "Science": ["scientists", "planet", "research", "discovery"],
    "Weather": ["rainfall", "flooding", "weather", "storm"],
}


def analyze_sentiment(headline):
    """Return Positive, Negative, or Neutral for a news headline."""
    scores = analyzer.polarity_scores(headline)
    compound_score = scores["compound"]

    if compound_score >= 0.05:
        return "Positive"
    elif compound_score <= -0.05:
        return "Negative"
    else:
        return "Neutral"


def categorize_news(headline):
    """Identify a category by checking for its keywords."""
    headline_lower = headline.lower()

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in headline_lower:
                return category

    return "General"


def load_news(file_path):
    """Read news from CSV and prepare category and sentiment information."""
    news_items = []

    with open(file_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames is None or "headline" not in reader.fieldnames:
            raise ValueError('The CSV file must contain a "headline" column.')

        for row in reader:
            headline = (row.get("headline") or "").strip()

            # Skip blank headline rows.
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


def display_news(news_items, count_label="Total matching news"):
    """Display a list of news items and the number of results."""
    if not news_items:
        print("\nNo matching news found.")
        print(f"{count_label}: 0")
        return

    print()
    for number, item in enumerate(news_items, start=1):
        print(f"News {number}")
        print("Headline:", item["headline"])
        print("Source:", item["source"])
        print("Category:", item["category"])
        print("Sentiment:", item["sentiment"])
        print("----------------------------------------")

    print(f"{count_label}: {len(news_items)}")


def search_news(news_items, keyword):
    """Return headlines containing the user's search keyword."""
    keyword = keyword.strip().lower()

    return [
        item for item in news_items
        if keyword in item["headline"].lower()
    ]


def filter_by_category(news_items, selected_category):
    """Return only news items belonging to the selected category."""
    return [
        item for item in news_items
        if item["category"].lower() == selected_category.lower()
    ]


def show_statistics(news_items):
    """Display category totals and sentiment totals."""
    if not news_items:
        print("\nThere is no news data to analyze.")
        return

    category_counts = Counter(item["category"] for item in news_items)
    sentiment_counts = Counter(item["sentiment"] for item in news_items)

    print("\n========== NEWS STATISTICS ==========")
    print("Total news articles:", len(news_items))

    print("\nNews by category:")
    for category in list(categories.keys()) + ["General"]:
        print(f"{category}: {category_counts.get(category, 0)}")

    print("\nNews by sentiment:")
    for sentiment in ["Positive", "Negative", "Neutral"]:
        print(f"{sentiment}: {sentiment_counts.get(sentiment, 0)}")

    print("=====================================")


def show_menu():
    """Display the main menu."""
    print("\n========== NEWSLENS ==========")
    print("1. View all news")
    print("2. Search news by keyword")
    print("3. Filter news by category")
    print("4. View news statistics")
    print("5. Exit")
    print("===============================")


def main():
    # main.py is inside src, while data/news.csv is in the project folder.
    project_folder = Path(__file__).resolve().parent.parent
    file_path = project_folder / "data" / "news.csv"

    try:
        news_items = load_news(file_path)
    except FileNotFoundError:
        print("Error: data/news.csv was not found.")
        print("Make sure your project has a data folder containing news.csv.")
        return
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print("Could not read the news CSV file:", error)
        return

    if not news_items:
        print("The CSV file does not contain any usable news headlines.")
        return

    print(f"\nNewsLens loaded {len(news_items)} news articles successfully.")

    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            display_news(news_items, "Total news")

        elif choice == "2":
            keyword = input("Enter a keyword to search: ").strip()

            if not keyword:
                print("Please enter a search keyword.")
                continue

            matching_news = search_news(news_items, keyword)
            display_news(matching_news)

        elif choice == "3":
            print("\nAvailable categories:")
            available_categories = list(categories.keys()) + ["General"]

            for number, category in enumerate(available_categories, start=1):
                print(f"{number}. {category}")

            selected = input("Enter a category name: ").strip()

            if selected.lower() not in [name.lower() for name in available_categories]:
                print("Invalid category. Please choose a category from the list.")
                continue

            matching_news = filter_by_category(news_items, selected)
            display_news(matching_news, "Total news in this category")

        elif choice == "4":
            show_statistics(news_items)

        elif choice == "5":
            print("Thank you for using NewsLens. Goodbye!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
