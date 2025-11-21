import reflex as rx
from app.states.mood_state import MoodState


def date_selector() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.icon("chevron-left", class_name="w-5 h-5 text-gray-600"),
            class_name="p-2 rounded-full hover:bg-gray-100 transition-colors",
        ),
        rx.el.div(
            rx.icon("calendar", class_name="w-4 h-4 text-teal-500 mr-2"),
            rx.el.span(
                MoodState.current_date_display,
                class_name="text-sm font-medium text-gray-700",
            ),
            class_name="flex items-center px-4 py-2 bg-white border border-gray-200 rounded-lg shadow-sm mx-2",
        ),
        rx.el.button(
            rx.icon("chevron-right", class_name="w-5 h-5 text-gray-600"),
            class_name="p-2 rounded-full hover:bg-gray-100 transition-colors",
        ),
        class_name="flex items-center justify-center py-4",
    )