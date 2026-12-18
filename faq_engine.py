import json

import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import RegexpTokenizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- Step 2: preprocess the text with NLTK ----------


def _load_stopwords():
    """Common words like 'the', 'is', 'a' that don't help matching."""
    try:
        nltk.download("stopwords", quiet=True)
        return set(stopwords.words("english"))
    except Exception:
        return set()  # works without them too (just a bit less accurate)


STOP_WORDS = _load_stopwords()
tokenizer = RegexpTokenizer(r"[a-z0-9]+")   # tokenize: keep only words and numbers
stemmer = PorterStemmer()                   # "shipping", "shipped" -> "ship"

GREETINGS = {"hi", "hello", "hey", "hii", "good morning", "good evening"}
THANKS = {"thanks", "thank you", "thx", "ty"}


def preprocess(text):
    """lowercase -> tokenize -> remove stop words -> stem."""
    tokens = tokenizer.tokenize(text.lower())
    tokens = [stemmer.stem(t) for t in tokens if t not in STOP_WORDS]
    return " ".join(tokens)


# ---------- Step 3: match the user question with the best FAQ ----------


class FAQBot:
    def __init__(self, faq_file="faqs.json", threshold=0.15):
        # Step 1: load the collected FAQs (questions and answers)
        with open(faq_file, encoding="utf-8") as f:
            self.faqs = json.load(f)
        self.threshold = threshold

        # The question is repeated so its words count more than the answer's words.
        # "keywords" are extra words people may use (like "abroad" for "internationally").
        documents = [
            preprocess(
                f"{item['question']} {item['question']} "
                f"{item.get('keywords', '')} {item['answer']}"
            )
            for item in self.faqs
        ]
        self.vectorizer = TfidfVectorizer()
        self.faq_matrix = self.vectorizer.fit_transform(documents)

    def get_answer(self, user_text):
        """Return (answer, similarity_score, matched_question)."""
        cleaned = user_text.lower().strip(" !.?")
        if cleaned in GREETINGS:
            return ("Hello! 👋 Ask me anything about orders, shipping, returns "
                    "or payments."), 1.0, None
        if cleaned in THANKS:
            return "You're welcome! 😊 Is there anything else I can help with?", 1.0, None

        processed = preprocess(user_text)
        if not processed:
            return "Sorry, I didn't get that. Could you rephrase your question?", 0.0, None

        user_vector = self.vectorizer.transform([processed])
        scores = cosine_similarity(user_vector, self.faq_matrix)[0]   # cosine similarity
        best = int(scores.argmax())
        best_score = float(scores[best])

        if best_score < self.threshold:
            return ("Sorry, I couldn't find an answer to that. Try asking about "
                    "shipping, returns, refunds, payments or your account."), best_score, None

        item = self.faqs[best]
        return item["answer"], best_score, item["question"]
