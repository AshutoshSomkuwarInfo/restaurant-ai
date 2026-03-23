# 🍽 AI-Powered Restaurant Review Intelligence System

## 📌 Overview

This project is an **AI-driven restaurant review analysis platform** that transforms unstructured customer reviews into structured business insights.

It leverages **transformer-based NLP (RoBERTa)** to perform **aspect-level sentiment analysis** and provides actionable insights via an interactive dashboard.

---

## 🚀 Key Features

### 🔍 Aspect-Based Sentiment Analysis (ABSA)

* Extracts key aspects from reviews:

  * Food
  * Service
  * Ambience
  * Price
  * Hygiene
  * Delivery
* Performs **aspect-aware sentiment analysis** using contextual sentence extraction

---

### 🤖 Transformer-Based Sentiment Model

* Uses **RoBERTa (cardiffnlp/twitter-roberta-base-sentiment)**
* Handles long reviews using:

  * Input truncation
  * Max token length control (512)
* Converts model outputs into:

  * POSITIVE
  * NEUTRAL
  * NEGATIVE

---

### 📊 Interactive Dashboard (Streamlit)

* 🥧 Sentiment Distribution
* 📊 Aspect Frequency
* 📊 Aspect vs Sentiment Breakdown
* 🚨 Top Complaint Areas
* 🌟 Best Performing Aspect
* 📌 Summary Metrics (Total, Positive, Negative)

---

## 🧠 Tech Stack

| Component       | Technology                         |
| --------------- | ---------------------------------- |
| Frontend        | Streamlit                          |
| NLP Model       | HuggingFace Transformers (RoBERTa) |
| Programming     | Python                             |
| Data Processing | Pandas                             |
| Visualization   | Plotly                             |

---

## 📂 Project Structure

```
restaurant-ai/
│
├── dashboard/
│   ├── dashboard_app.py      # Main Streamlit app
│   ├── aspect.py             # Aspect extraction logic
│   ├── sentiment.py          # RoBERTa sentiment model
│
├── reviews.csv               # Dataset
├── requirements.txt
├── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd restaurant-ai
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
# OR
.venv\Scripts\activate      # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run Application

```bash
streamlit run dashboard/dashboard_app.py
```

---

## 📊 How It Works

1. Load dataset (`reviews.csv`)
2. Extract aspects from each review
3. Identify relevant sentence for each aspect
4. Perform sentiment analysis using RoBERTa
5. Aggregate results
6. Generate insights and visualize in dashboard

---

## 🧪 Example

**Input Review:**

```
Food was amazing but service was slow
```

**Output:**

```
Food → Positive  
Service → Negative
```

---

## 📈 Insights Generated

* Identify most problematic aspects (e.g., service issues)
* Detect best-performing areas (e.g., food quality)
* Provide overall sentiment distribution
* Enable data-driven decision-making

---

## ⚠️ Limitations

* Aspect extraction is rule-based (keyword matching)
* Model is pretrained (not fine-tuned on custom dataset)
* Very long reviews are truncated

---

## 🔮 Future Improvements

* 🔥 True ABSA using token-level classification
* 🧠 Fine-tuned RoBERTa on restaurant dataset
* 📊 Time-series trend analysis
* 🗄️ Database integration (PostgreSQL)
* ☁️ Cloud deployment (AWS)


## 📜 License

This project is developed for academic and educational purposes.