import reflex as rx
from app.states.mood_state import MoodState


def stat_card(
    title: str, value: str, subtext: str, icon: str, color_class: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"w-6 h-6 {color_class}"),
            class_name="p-3 rounded-full bg-gray-50 mb-4 w-fit",
        ),
        rx.el.h3(title, class_name="text-sm font-medium text-gray-500 mb-1"),
        rx.el.p(value, class_name="text-2xl font-bold text-gray-900 mb-1"),
        rx.el.p(subtext, class_name="text-xs text-gray-400"),
        class_name="bg-white p-6 rounded-2xl shadow-md border border-gray-100 hover:shadow-lg transition-shadow",
    )


def today_overview_section() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Today's Overview",
            class_name="text-xl font-medium text-gray-800 mb-6 font-['Roboto']",
        ),
        rx.el.div(
            rx.cond(
                MoodState.has_entry_today,
                stat_card(
                    "Mood Score",
                    MoodState.todays_entry["score"].to_string() + "/10",
                    "Daily check-in complete",
                    "smile",
                    "text-teal-500",
                ),
                stat_card(
                    "Mood Score",
                    "Not Tracked",
                    "Check in to track mood",
                    "smile",
                    "text-gray-400",
                ),
            ),
            stat_card(
                "Foods Logged",
                MoodState.foods_logged_count.to_string(),
                "Items recorded today",
                "apple",
                "text-orange-500",
            ),
            stat_card(
                "Journal",
                rx.cond(MoodState.journal_entry_completed, "Completed", "Pending"),
                "Daily reflection",
                "book",
                "text-purple-500",
            ),
            class_name="grid grid-cols-1 md:grid-cols-3 gap-6",
        ),
        class_name="mb-12",
    )


def recent_activity_mock() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Recent Activity",
            class_name="text-xl font-medium text-gray-800 mb-6 font-['Roboto']",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "Yesterday", class_name="text-sm font-bold text-gray-500 w-24"
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Mood: 7/10",
                            class_name="text-sm font-medium text-gray-800 mr-4",
                        ),
                        rx.el.span(
                            "Pizza, Salad, Coffee",
                            class_name="text-sm text-gray-500 truncate",
                        ),
                        class_name="flex-1 flex flex-col sm:flex-row",
                    ),
                    class_name="flex items-center p-4 border-b border-gray-100 last:border-0",
                ),
                rx.el.div(
                    rx.el.span(
                        "2 Days ago", class_name="text-sm font-bold text-gray-500 w-24"
                    ),
                    rx.el.div(
                        rx.el.span(
                            "Mood: 5/10",
                            class_name="text-sm font-medium text-gray-800 mr-4",
                        ),
                        rx.el.span(
                            "Burger, Fries, Soda",
                            class_name="text-sm text-gray-500 truncate",
                        ),
                        class_name="flex-1 flex flex-col sm:flex-row",
                    ),
                    class_name="flex items-center p-4 border-b border-gray-100 last:border-0",
                ),
                class_name="bg-white rounded-2xl shadow-md border border-gray-100",
            )
        ),
    )


def dashboard_page() -> rx.Component:
    return rx.el.div(
        today_overview_section(), recent_activity_mock(), class_name="animate-fade-in"
    )