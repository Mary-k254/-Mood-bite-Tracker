import reflex as rx
from datetime import datetime
from textblob import TextBlob
from typing import TypedDict


class JournalEntry(TypedDict):
    id: str
    date: str
    time: str
    content: str
    sentiment_score: float
    sentiment_label: str


class JournalState(rx.State):
    entries: list[JournalEntry] = [
        {
            "id": "1",
            "date": "2023-10-28",
            "time": "20:00",
            "content": "Had a really energetic day today! The workout in the morning helped a lot.",
            "sentiment_score": 0.6,
            "sentiment_label": "Positive",
        },
        {
            "id": "2",
            "date": "2023-10-29",
            "time": "21:30",
            "content": "Feeling a bit stressed about the upcoming deadline. Need to relax.",
            "sentiment_score": -0.2,
            "sentiment_label": "Negative",
        },
    ]
    current_entry: str = ""

    @rx.event
    def set_current_entry(self, value: str):
        self.current_entry = value

    @rx.event
    def add_entry(self):
        if not self.current_entry.strip():
            return rx.toast("Please write something first!", duration=2000)
        blob = TextBlob(self.current_entry)
        polarity = blob.sentiment.polarity
        if polarity > 0.1:
            label = "Positive"
        elif polarity < -0.1:
            label = "Negative"
        else:
            label = "Neutral"
        new_entry: JournalEntry = {
            "id": datetime.now().strftime("%Y%m%d%H%M%S"),
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M"),
            "content": self.current_entry,
            "sentiment_score": round(polarity, 2),
            "sentiment_label": label,
        }
        self.entries.insert(0, new_entry)
        self.current_entry = ""
        return rx.toast("Journal entry saved!", duration=3000)