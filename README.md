# 📰 NewsLens – News Category and Sentiment Analyzer

**NewsLens** is a Python-based news analysis application that categorizes news headlines into different topics and analyzes their sentiment using VADER Sentiment Analysis.

The project helps users understand news content by identifying its category, searching headlines using keywords, and determining whether the news has a Positive, Negative, or Neutral sentiment.

---

## 🎯 Project Objectives

- Categorize news headlines automatically.
- Analyze the sentiment of news headlines.
- Search news using specific keywords.
- Display category-wise news summaries.
- Generate sentiment analysis summaries.
- Read and process news data from CSV files.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| CSV | Storing and reading news data |
| VADER | Sentiment analysis |
| Collections | Category and sentiment counting |
| Pathlib | File and directory management |

---

## ✨ Key Features

### 1. News Categorization
Classifies news headlines into six categories:

- 🏆 Sports
- 💻 Technology
- 💼 Business
- 🏛️ Politics
- 🔬 Science
- 🌦️ Weather

### 2. Sentiment Analysis
Uses VADER to analyze the emotional tone of news headlines.

Three sentiment classifications:
- Positive
- Negative
- Neutral

### 3. Keyword Search
Allows users to search for specific words or topics in news headlines.

### 4. Category Summary
Displays the number of news articles belonging to each category.

### 5. Sentiment Summary
Provides an overview of positive, negative, and neutral news.

### 6. CSV Dataset
Loads news headlines and their sources from a CSV file for analysis.

---

## 🧠 Sentiment Analysis Logic

NewsLens uses the VADER compound score to classify sentiment.

| Compound Score | Sentiment |
|---|---|
| ≥ 0.05 | Positive |
| ≤ -0.05 | Negative |
| Between -0.05 and 0.05 | Neutral |

## 📂 Project Structure

NewsLens/
│
├── data/
│   └── news.csv
│
├── src/
│   └── main.py
│
├── test
│
└── README.md

### File and Folder Description

| File/Folder | Description |
|---|---|
| `data/` | Stores the project dataset. |
| `news.csv` | Contains news headlines and their sources. |
| `src/` | Contains the main Python source code. |
| `main.py` | Main program responsible for news categorization and sentiment analysis. |
| `test` | Test file included in the project. |
| `README.md` | Contains project documentation and instructions. |

## 📊 Sample Dataset Format

The project uses CSV data containing news headlines and their sources.

| headline | source |
|---|---|
| India wins the cricket match | Sports News |
| New technology launched | Tech News |
| Stock market shows growth | Business News |

## 🔮 Future Improvements

- Integration with real-time news APIs.
- Graphical user interface.
- Interactive sentiment visualization.
- More advanced machine learning-based categorization.
- Support for additional news categories.

## 👨‍💻 Developer

**Aman Singh**

GitHub: [@amansingh8998](https://github.com/amansingh8998)

## 📜 License

This project is developed for educational and academic purposes.

⭐ If you find this project interesting, feel free to explore the repository!
