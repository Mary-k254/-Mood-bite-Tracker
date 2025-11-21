import reflex as rx
from app.states.journal_state import JournalState, JournalEntry


def sentiment_badge(label: str, score: float) -> rx.Component:
    color_map = {
        "Positive": "bg-green-100 text-green-800 border-green-200",
        "Negative": "bg-red-100 text-red-800 border-red-200",
        "Neutral": "bg-gray-100 text-gray-800 border-gray-200",
    }
    return rx.el.span(
        f"{label} ({score})",
        class_name=rx.match(
            label,
            (
                "Positive",
                "text-xs font-medium px-2.5 py-0.5 rounded-full bg-green-100 text-green-800 border border-green-200",
            ),
            (
                "Negative",
                "text-xs font-medium px-2.5 py-0.5 rounded-full bg-red-100 text-red-800 border border-red-200",
            ),
            "text-xs font-medium px-2.5 py-0.5 rounded-full bg-gray-100 text-gray-800 border border-gray-200",
        ),
    )


def entry_card(entry: JournalEntry) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    entry["date"], class_name="text-sm font-semibold text-gray-500"
                ),
                rx.el.span(" • ", class_name="text-gray-300 mx-2"),
                rx.el.span(entry["time"], class_name="text-sm text-gray-400"),
                class_name="flex items-center",
            ),
            sentiment_badge(entry["sentiment_label"], entry["sentiment_score"]),
            class_name="flex justify-between items-center mb-2",
        ),
        rx.el.p(
            entry["content"],
            class_name="text-gray-700 whitespace-pre-wrap leading-relaxed",
        ),
        class_name="bg-white p-5 rounded-xl shadow-sm border border-gray-100 hover:shadow-md transition-shadow mb-4",
    )


def journal_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Journal",
            class_name="text-2xl font-normal text-gray-800 mb-6 font-['Roboto']",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.label(
                    "How are you feeling today?",
                    class_name="block text-sm font-medium text-gray-700 mb-2",
                ),
                rx.el.textarea(
                    placeholder="Write about your day, your meals, or your mood...",
                    on_change=JournalState.set_current_entry,
                    class_name="w-full h-32 p-4 border border-gray-200 rounded-xl focus:ring-2 focus:ring-teal-500 focus:border-transparent resize-none text-base mb-4",
                    default_value=JournalState.current_entry,
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("send", class_name="w-4 h-4 mr-2"),
                        "Save Entry",
                        on_click=JournalState.add_entry,
                        class_name="flex items-center px-6 py-2.5 bg-teal-500 text-white font-medium rounded-full shadow-md hover:bg-teal-600 transition-colors active:scale-95",
                    ),
                    class_name="flex justify-end",
                ),
                class_name="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 mb-8",
            ),
            rx.el.div(
                rx.el.h3(
                    "Past Entries", class_name="text-lg font-medium text-gray-800 mb-4"
                ),
                rx.cond(
                    JournalState.entries.length() > 0,
                    rx.foreach(JournalState.entries, entry_card),
                    rx.el.div(
                        "No entries yet. Start writing above!",
                        class_name="text-center text-gray-400 py-8",
                    ),
                ),
            ),
            class_name="max-w-3xl mx-auto",
        ),
        class_name="animate-fade-in",
    )