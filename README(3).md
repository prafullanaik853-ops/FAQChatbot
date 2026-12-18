# FAQ Chatbot

Built as **Task 2** of the CodeAlpha Artificial Intelligence Internship.

A chatbot that answers customer questions by finding the most similar FAQ. The sample topic is a fictional online store ("ShopEasy"), but you can replace `faqs.json` with FAQs for any topic or product.

## How It Works

1. **Collect FAQs:** questions and answers are stored in `faqs.json`.
2. **Preprocess with NLTK:** text is lowercased, tokenized, cleaned of stop words and stemmed (so "shipping" and "shipped" both become "ship").
3. **Match with cosine similarity:** FAQs and the user's question are converted to TF-IDF vectors (scikit-learn), and the FAQ with the highest cosine similarity is selected.
4. **Display the best answer** as a chatbot reply, together with the matched FAQ and its similarity score. If nothing is similar enough, the bot says it could not find an answer.
5. **Chat UI:** a simple chat interface built with Streamlit.

## Features

- NLP preprocessing (tokenize, stop-word removal, stemming)
- TF-IDF + cosine similarity matching
- Handles greetings and thank-you messages
- Fallback message for questions it cannot answer
- Easy to customize: just edit `faqs.json`

## Tech Stack

Python, NLTK, scikit-learn, Streamlit

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

An internet connection is needed the first time, to download the NLTK stop-word list.

## Project Files

- `faqs.json`: the FAQ questions and answers
- `faq_engine.py`: preprocessing and matching logic
- `app.py`: the Streamlit chat interface

## Author

YOUR NAME, CodeAlpha AI Intern
