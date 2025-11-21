import reflex as rx
import json
from app.states.mood_state import MoodState
from app.states.food_state import FoodState
from app.states.journal_state import JournalState


class SettingsState(rx.State):
    notifications_enabled: bool = True
    dark_mode: bool = False
    data_sharing: bool = False

    @rx.event
    def toggle_notifications(self):
        self.notifications_enabled = not self.notifications_enabled

    @rx.event
    def toggle_data_sharing(self):
        self.data_sharing = not self.data_sharing

    @rx.event
    async def export_data(self):
        mood_state = await self.get_state(MoodState)
        food_state = await self.get_state(FoodState)
        journal_state = await self.get_state(JournalState)
        export_data = {
            "mood_entries": mood_state.entries,
            "food_logs": food_state.food_logs,
            "journal_entries": journal_state.entries,
            "preferences": {
                "notifications": self.notifications_enabled,
                "data_sharing": self.data_sharing,
            },
        }
        json_str = json.dumps(export_data, indent=2)
        return rx.download(data=json_str, filename="moodbite_data_export.json")