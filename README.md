# 🍽 Restaurant Review Intelligence System

## 📌 Overview

This project is an **AI-powered restaurant review analysis system** that converts unstructured customer reviews into meaningful business insights.

It performs:

* ✅ Aspect-Based Sentiment Analysis (ABSA)
* ✅ Sentiment Classification using Transformer models
* ✅ Insight generation for business decisions
* ✅ Interactive dashboard visualization using Streamlit

---

## 🚀 Features

### 🔍 Review Analysis

* Extracts key aspects:

  * Food
  * Service
  * Ambience
  * Price
  * Hygiene
  * Delivery
* Performs sentiment analysis for each aspect

---

### 📊 Dashboard Insights

* Sentiment distribution (Pie Chart)
* Aspect frequency (Bar Chart)
* Aspect vs Sentiment breakdown
* 🚨 Top complaint areas
* 🌟 Best performing aspect
* 📈 Summary metrics

---

## 🧠 Tech Stack

| Component       | Technology               |
| --------------- | ------------------------ |
| Frontend        | Streamlit                |
| Backend (logic) | Python                   |
| NLP Model       | HuggingFace Transformers |
| Data Handling   | Pandas                   |
| Visualization   | Plotly                   |

---

## 📂 Project Structure

```
restaurant-ai/
│
├── dashboard/
│   ├── dashboard_app.py
│   ├── aspect.py
│   ├── sentiment.py
│
├── reviews.csv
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
3. Perform sentiment analysis using transformer model
4. Aggregate results
5. Visualize insights on dashboard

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

## ⚠️ Limitations

* Aspect extraction is rule-based (can be improved)
* Uses pretrained sentiment model (not fine-tuned)
* Long reviews are truncated for model compatibility

---

## 🔮 Future Improvements

* 🔥 True ABSA using fine-tuned transformer models
* 📊 Time-based trend analysis
* 🗄️ Database integration (PostgreSQL)
* 🌍 Multilingual support
* ☁️ Deployment on AWS

---

## 👨‍💻 Authors

* Ashutosh Somkuwar
* Ricky Deeven
* Yashwant H Shirname

---

## 📜 License

This project is for academic and educational purposes.
