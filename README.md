# 🛍️ SpecSense AI

> An LLM-powered product recommendation system that understands natural language queries, extracts structured constraints, and delivers explainable, transparent product matches — built with Google Gemini API, LangChain, and Streamlit.

---

## 📌 Project Overview

In digital commerce ecosystems, matching users to the right products is a critical driver of engagement. Traditional recommender systems rely on rigid filters or historical behavior and often fail to capture the real-time context and intent behind a user's need.

**SpecSense AI** bridges this gap by leveraging Generative AI to process a user's natural language preferences and intelligently match them to the most suitable products from a structured catalog. Instead of overwhelming users with irrelevant choices, it offers **context-aware, explainable recommendations** backed by structured product features.

---

## ✨ Key Features

- **Natural Language Query Understanding** — Accepts free-form queries like *"lightweight laptop under ₹50k good for coding"*
- **Hard Constraint Extraction** — Identifies non-negotiable requirements: budget, weight, RAM, storage
- **Soft Preference Matching** — Associates vague preferences like *"good for coding"* or *"travel-friendly"* with relevant specs
- **Explainable Recommendations** — Each product shows hard matches, soft matches, trade-offs, and unmet needs
- **Gap Detection** — Flags when no perfect match exists and shows best alternatives with rationale
- **Match Scoring** — Ranks products 0–100 based on overall fit
- **Real-World Insights** — Customer review snippets enriched into recommendations
- **Live Product News** — Fetches related deals and news via Serper API
- **Structured Output Validation** — Uses Pydantic models to ensure consistent, reliable LLM outputs
- **Interactive UI** — Clean Streamlit interface for live query analysis

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.12+ |
| LLM API | Google Generative AI (Gemini 2.5 Flash) |
| LLM Framework | LangChain + LangChain-Google-GenAI |
| Web Interface | Streamlit |
| Data Handling | Pandas |
| Output Validation | Pydantic v2 |
| Web Search | Serper API |
| Environment Management | python-dotenv |

---

## 📁 Folder Structure

```
SpecSenseAI/
│
├── .env                    # Environment variables (API keys)
├── .gitignore              # Git ignore rules
│
├── app.py                  # Main Streamlit application entry point
├── config.py               # Configuration — loads API keys
├── dataset_loader.py       # CSV loader and prompt formatter
├── dataset.csv             # Product catalog (laptops + smartphones)
├── evaluation.py           # Recommendation evaluation logic
├── internet_search.py      # Serper API web search integration
├── prompt.py               # LangChain prompt templates
├── product_matcher.py      # Core recommendation chain (LLM + parser)
├── run_evaluation.py       # Script to run batch evaluation
├── schema.py               # Pydantic data models
├── test_evaluation.py      # Unit tests for evaluation logic
└── requirements.txt        # Python dependencies
```

---

## ⚙️ Setup Instructions

### Prerequisites

- Python 3.12 or higher
- A valid [Google Gemini API key](https://aistudio.google.com/app/apikey)
- (Optional) A [Serper API key](https://serper.dev) for live product news

### 1. Clone the Repository

```bash
git clone https://github.com/dumpty-420/SpecSense-AI.git
cd SpecSense-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
source .venv/bin/activate        # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_gemini_api_key_here
SERPER_API_KEY=your_serper_api_key_here   # optional
```

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The app will open at `http://localhost:8501`.

---

## 🖥️ How It Works

### User Flow

1. **User enters a natural language query**
   e.g. *"Looking for a lightweight laptop under ₹50000, good for coding and long battery backup"*

2. **Intent Understanding & Constraint Extraction**
   - Hard constraints: budget ₹50000, lightweight
   - Soft preferences: good for coding, long battery backup

3. **Matching Engine**
   - Hard match: filter products within budget and weight
   - Soft match: associate "coding" with RAM, processor; "battery" with battery hours

4. **Recommendation + Transparency Layer**
   Each product shows:
   - ✅ Hard matches
   - 💡 Soft matches
   - ⚖️ Trade-offs
   - ❌ Unmet needs
   - 📝 Recommendation rationale

5. **Gap Detection**
   If no perfect match: *"No products meet all criteria. Showing best alternatives..."*

6. **Enrichment with Real-World Insights**
   Customer review snippets and live product news

---

## 📊 Dataset

The `dataset.csv` contains a sample product catalog with:

| Column | Description |
|---|---|
| `product_id` | Unique product identifier |
| `name` | Product name |
| `category` | laptop / smartphone |
| `price` | Price in INR |
| `weight_kg` | Weight in kilograms |
| `ram_gb` | RAM in GB |
| `storage_gb` | Storage in GB |
| `battery_hours` | Battery life in hours |
| `processor` | Processor name |
| `description` | Product description |
| `tags` | Space-separated feature tags |
| `review_snippet` | Sample customer review |

---

## 🧪 Running Tests

```bash
pytest test_evaluation.py -v
```

---

## 🔭 Future Extensions

- **Multi-language Support** — Translate non-English queries before processing
- **User Profile Integration** — Age, purchase history, context tags for personalization
- **Threat/Fake Product Detection** — Flag suspicious listings
- **Expanded Catalog** — Connect to live e-commerce APIs (Flipkart, Amazon)
- **Feedback Loop** — Capture user ratings to improve future recommendations

---

## 🔐 Security Note

- Never commit your `.env` file or API keys to the repository
- All sensitive credentials are managed via environment variables using `python-dotenv`
- The `.gitignore` file excludes `.env` automatically

---

## 👤 Author

**SEERAT**
- GitHub: [@dumpty-420](https://github.com/dumpty-420)
- LinkedIn: [SeeratChugh](https://linkedin.com/in/SeeratChugh)

---

