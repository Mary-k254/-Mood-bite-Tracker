import reflex as rx
from typing import TypedDict
from datetime import datetime


class MoodEntry(TypedDict):
    date: str
    score: int
    emotions: list[str]
    note: str


class MoodState(rx.State):
    current_score: int = 5
    selected_emotions: list[str] = []
    note: str = ""
    entries: list[MoodEntry] = [
        {"date": "2023-10-25", "score": 6, "emotions": ["Calm"], "note": ""},
        {"date": "2023-10-26", "score": 7, "emotions": ["Happy"], "note": ""},
        {"date": "2023-10-27", "score": 5, "emotions": ["Tired"], "note": ""},
        {
            "date": "2023-10-28",
            "score": 8,
            "emotions": ["Energetic", "Happy"],
            "note": "",
        },
        {"date": "2023-10-29", "score": 4, "emotions": ["Stressed"], "note": ""},
        {"date": "2023-10-30", "score": 7, "emotions": ["Calm"], "note": ""},
    ]
    available_emotions: list[str] = [
        "Happy",
        "Sad",
        "Anxious",
        "Energetic",
        "Calm",
        "Stressed",
        "Tired",
        "Excited",
    ]
    foods_logged_count: int = 3
    journal_entry_completed: bool = False

    @rx.var
    def current_date_display(self) -> str:
        return datetime.now().strftime("%B %d, %Y")

    @rx.var
    def todays_entry(self) -> MoodEntry | None:
        today_str = datetime.now().strftime("%Y-%m-%d")
        for entry in self.entries:
            if entry["date"] == today_str:
                return entry
        return None

    @rx.var
    def has_entry_today(self) -> bool:
        return self.todays_entry is not None

    @rx.event
    def set_score(self, value: str):
        self.current_score = int(value)

    @rx.event
    def toggle_emotion(self, emotion: str):
        if emotion in self.selected_emotions:
            self.selected_emotions.remove(emotion)
        else:
            self.selected_emotions.append(emotion)

    @rx.event
    def set_note(self, value: str):
        self.note = value

    @rx.event
    def submit_entry(self):
        today_str = datetime.now().strftime("%Y-%m-%d")
        self.entries = [e for e in self.entries if e["date"] != today_str]
        new_entry: MoodEntry = {
            "date": today_str,
            "score": self.current_score,
            "emotions": self.selected_emotions,
            "note": self.note,
        }
        self.entries.append(new_entry)
        return rx.toast("Mood tracked successfully!", duration=3000)