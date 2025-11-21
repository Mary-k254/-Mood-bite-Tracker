import reflex as rx
from app.states.mood_state import MoodState


def mood_slider() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.span("Mood Score", class_name="text-base font-medium text-gray-700"),
            rx.el.span(
                MoodState.current_score, class_name="text-2xl font-bold text-teal-500"
            ),
            class_name="flex justify-between items-center mb-4",
        ),
        rx.el.input(
            type="range",
            min="1",
            max="10",
            default_value=MoodState.current_score,
            key=MoodState.current_score.to_string(),
            on_change=MoodState.set_score.throttle(50),
            class_name="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer accent-teal-500",
        ),
        rx.el.div(
            rx.el.span("Awful", class_name="text-xs text-gray-500"),
            rx.el.span("Excellent", class_name="text-xs text-gray-500"),
            class_name="flex justify-between mt-2",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-md border border-gray-100 mb-6",
    )


def emotion_chip(label: str) -> rx.Component:
    is_selected = MoodState.selected_emotions.contains(label)
    return rx.el.button(
        label,
        on_click=lambda: MoodState.toggle_emotion(label),
        class_name=rx.cond(
            is_selected,
            "px-4 py-2 rounded-full text-sm font-medium bg-teal-100 text-teal-700 border border-teal-200 shadow-sm transition-all",
            "px-4 py-2 rounded-full text-sm font-medium bg-white text-gray-600 border border-gray-200 hover:bg-gray-50 transition-all",
        ),
    )


def emotion_selector() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "How are you feeling?", class_name="text-lg font-medium text-gray-800 mb-4"
        ),
        rx.el.div(
            rx.foreach(MoodState.available_emotions, emotion_chip),
            class_name="flex flex-wrap gap-2",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-md border border-gray-100 mb-6",
    )


def mood_tracker() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Daily Check-in",
            class_name="text-2xl font-normal text-gray-800 mb-6 font-['Roboto']",
        ),
        mood_slider(),
        emotion_selector(),
        rx.el.div(
            rx.el.button(
                "Save Entry",
                on_click=MoodState.submit_entry,
                class_name="w-full sm:w-auto px-8 py-3 bg-teal-500 text-white font-medium rounded-full shadow-lg hover:bg-teal-600 hover:shadow-xl transition-all transform active:scale-95",
            ),
            class_name="flex justify-end",
        ),
        class_name="max-w-2xl mx-auto",
    )