import re
import string
from typing import Iterable, List

import numpy as np
from sklearn.base import BaseEstimator, TransformerMixin


STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "been", "by", "for", "from",
    "has", "have", "if", "in", "is", "it", "its", "of", "on", "or", "our",
    "please", "that", "the", "this", "to", "was", "we", "will", "with", "you",
    "your", "us", "can", "could", "should", "would", "i", "me", "my", "they",
    "them", "their", "he", "she", "his", "her", "not", "do", "does", "did",
}

URGENCY_WORDS = {
    "urgent", "immediately", "now", "today", "quickly", "final", "warning",
    "limited", "last", "expire", "expires", "soon", "instant", "within",
    "hours", "action", "required", "verify", "confirm",
}

THREAT_WORDS = {
    "arrest", "jail", "custody", "case", "legal", "notice", "penalty",
    "blocked", "suspended", "deactivated", "frozen", "ban", "banned",
    "investigation", "crime", "fraud", "money laundering", "warrant",
}

AUTHORITY_WORDS = {
    "cbi", "rbi", "police", "court", "government", "govt", "income tax",
    "tax department", "customs", "fbi", "irs", "officer", "department",
    "cyber cell", "law enforcement",
}

MONEY_WORDS = {
    "money", "transfer", "payment", "pay", "fine", "fee", "fees", "upi",
    "pin", "bank", "account", "wallet", "bitcoin", "btc", "refund",
    "prize", "lottery", "deposit", "commission", "amount", "cash",
}

RISK_PHRASES = sorted(
    URGENCY_WORDS | THREAT_WORDS | AUTHORITY_WORDS | MONEY_WORDS,
    key=len,
    reverse=True,
)


def clean_text(text: str) -> str:
    """Normalize text for vectorization while preserving scam-relevant tokens."""
    text = str(text or "").lower()
    text = re.sub(r"https?://\S+|www\.\S+", " urltoken ", text)
    text = re.sub(r"\+?\d[\d\s\-]{7,}\d", " phonetoken ", text)
    text = re.sub(r"(₹|rs\.?|inr|\$|usd|eur|£)\s*\d+[\d,\.]*", " moneytoken ", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()

    tokens = []
    for token in text.split():
        if token in STOPWORDS:
            continue
        tokens.append(_simple_lemma(token))
    return " ".join(tokens)


def _simple_lemma(token: str) -> str:
    for suffix in ("ing", "ed", "es", "s"):
        if len(token) > len(suffix) + 3 and token.endswith(suffix):
            return token[: -len(suffix)]
    return token


def highlight_terms(text: str) -> List[str]:
    lowered = str(text or "").lower()
    found = []
    for phrase in RISK_PHRASES:
        if phrase in lowered:
            found.append(phrase)
    if re.search(r"https?://\S+|www\.\S+", lowered):
        found.append("link")
    if re.search(r"\+?\d[\d\s\-]{7,}\d", lowered):
        found.append("phone number")
    if re.search(r"(₹|rs\.?|inr|\$|usd|eur|£)\s*\d+", lowered):
        found.append("money amount")
    return list(dict.fromkeys(found))[:12]


class ScamFeatureExtractor(BaseEstimator, TransformerMixin):
    def fit(self, texts: Iterable[str], y=None):
        self.is_fitted_ = True
        return self

    def transform(self, texts: Iterable[str]):
        rows = []
        for text in texts:
            lowered = str(text or "").lower()
            words = re.findall(r"[a-z0-9]+", lowered)
            word_count = max(len(words), 1)

            urgency = _count_terms(lowered, URGENCY_WORDS)
            threat = _count_terms(lowered, THREAT_WORDS)
            authority = _count_terms(lowered, AUTHORITY_WORDS)
            money = _count_terms(lowered, MONEY_WORDS)
            has_url = int(bool(re.search(r"https?://\S+|www\.\S+", lowered)))
            has_phone = int(bool(re.search(r"\+?\d[\d\s\-]{7,}\d", lowered)))
            has_amount = int(bool(re.search(r"(₹|rs\.?|inr|\$|usd|eur|£)\s*\d+", lowered)))
            exclamations = lowered.count("!")
            uppercase_ratio = _uppercase_ratio(str(text or ""))

            rows.append(
                [
                    urgency,
                    threat,
                    authority,
                    money,
                    has_url,
                    has_phone,
                    has_amount,
                    exclamations,
                    uppercase_ratio,
                    (urgency + threat + authority + money) / word_count,
                ]
            )
        return np.asarray(rows, dtype=float)


def _count_terms(text: str, terms: set) -> int:
    return sum(1 for term in terms if term in text)


def _uppercase_ratio(text: str) -> float:
    letters = [char for char in text if char.isalpha()]
    if not letters:
        return 0.0
    return sum(1 for char in letters if char.isupper()) / len(letters)
