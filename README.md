# ML Engineer Assessment – KeaBuilder (Similarity System)

## 📌 Overview

This project implements a **minimal ML-based similarity system** designed for use within the KeaBuilder platform.

The goal is to match incoming user inputs (such as leads or prompts) with the most similar existing inputs using **semantic similarity**.

---

## 🎯 Objective

- Demonstrate practical ML understanding  
- Build a simple, working system  
- Show how ML can integrate into a real SaaS platform (KeaBuilder)

---

## ⚙️ Approach

The system uses:

- **Sentence Transformers (all-MiniLM-L6-v2)** for generating embeddings  
- **Cosine Similarity** to measure similarity between inputs  

This allows the system to understand **semantic meaning**, not just exact keyword matching.

### Example:


Query: "What is the cost?"
Match: "Please share pricing plans"


Even though "cost" and "pricing" are different words, the system correctly identifies them as similar.

---

## 🧪 Sample Input

```json
{
  "query": "What is the cost?"
}
```

### ✅ Sample Output

```bash
{
  "query": "What is the cost?",
  "top_match": {
    "id": "lead_002",
    "text": "Please share pricing plans"
  },
  "score": 0.35
}
```

## 🧠 How It Works

- Convert all inputs into vector embeddings  
- Convert query into embedding  
- Compute cosine similarity  
- Return the most similar input  

---

## 🏗️ KeaBuilder Integration (Concept)

This system can be integrated into KeaBuilder as follows:

- Detect duplicate or similar leads  
- Route leads to appropriate funnels  
- Match user prompts with automation templates  
- Improve chatbot responses  

### Production Flow:

```bash
User Input (KeaBuilder UI)
↓
Node.js Backend
↓
Python ML Service (REST API)
↓
Similarity Model
↓
Response
```


---

## 🚀 Running the Project

#### 1. Install dependencies
- pip install -r requirements.txt
#### 2. Run the script
python similarity_demo.py


---

### 📂 Project Structure

```bash
ml-assessment-keabuilder/
│
├── similarity_demo.py
├── sample_output.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

### 👨‍💻 Author
Prashant Gupta

---

### 🎥 Demo
https://www.loom.com/share/82bbc6b267f24f98a32be7ea332bf759