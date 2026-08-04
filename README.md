# 📈 Market Intelligence System

A Python-based Market Intelligence System that automates the collection, processing, and analysis of financial discussions from X (Twitter). The system extracts tweet data, performs text preprocessing, analyzes market sentiment, generates trading signals, and visualizes insights.

---

## 🚀 Features

- Automated browser management using Selenium
- Search tweets on X (Twitter)
- Automatic page scrolling
- Tweet extraction
- Tweet preprocessing and cleaning
- CSV and Parquet data storage
- TF-IDF based keyword extraction
- Sentiment analysis
- BUY / HOLD / SELL trading signal generation
- Data visualization using Matplotlib
- Modular and scalable architecture

---

## 🏗️ Project Architecture

```
                User Input
                     │
                     ▼
            Twitter Scraper (Selenium)
                     │
                     ▼
              Scroll Manager
                     │
                     ▼
             Tweet Extractor
                     │
                     ▼
            Market Pipeline
        ┌────────────┼────────────┐
        ▼            ▼            ▼
  Preprocessing   Storage     Analysis
        │            │            │
        ▼            ▼            ▼
   Clean Tweets   CSV/Parquet  Keywords
                                 │
                                 ▼
                           Sentiment Analysis
                                 │
                                 ▼
                          Trading Signal
                                 │
                                 ▼
                          Visualization
```

---

## 📂 Project Structure

```
market-intelligence-system/
│
├── data/
│   ├── tweets.csv
│   └── tweets.parquet
│
├── output/
│   ├── keywords.png
│   └── sentiment_distribution.png
│
├── src/
│   ├── analysis/
│   ├── config/
│   ├── core/
│   ├── extractor/
│   ├── models/
│   ├── pipeline/
│   ├── preprocessing/
│   ├── scraper/
│   ├── storage/
│   ├── utils/
│   └── visualization/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

- Python 3.12
- Selenium
- Pandas
- Scikit-learn
- Matplotlib
- WebDriver Manager
- Loguru
- Python Dotenv

---

## ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
cd market-intelligence-system
```

Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the environment

### macOS/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 📊 Output

The system generates:

- Cleaned tweet dataset (`tweets.csv`)
- Parquet dataset (`tweets.parquet`)
- Sentiment distribution chart
- Keyword frequency chart
- Market intelligence report
- BUY / HOLD / SELL trading signal

---

## 📸 Sample Output

```
========================================================
MARKET INTELLIGENCE REPORT
========================================================

Tweets Processed : 4

Average Sentiment : 0.42

Trading Signal : BUY

Top Keywords

AI
Tesla
Growth
NVIDIA
Microsoft
```

---

## 📈 Future Improvements

- Live tweet scraping with authenticated X session
- Real-time streaming analysis
- Dashboard using Streamlit
- Stock price integration
- LLM-based market summarization
- Multi-platform social media support

---

## ⚠️ Known Limitation

The scraping module is implemented using Selenium. During testing, X redirected automated search requests to its authentication flow, so the downstream processing pipeline is demonstrated using representative tweet data.

---

## 👨‍💻 Author

**Aman Kumar Singh**

GitHub: https://github.com/amansingh1426

LinkedIn: https://linkedin.com/in/aman-kumar-singh-254807288