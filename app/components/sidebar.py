import reflex as rx
from app.states.nav_state import NavState


def nav_item(icon: str, label: str) -> rx.Component:
    active_bg = "bg-teal-100 text-teal-900"
    inactive_bg = "text-gray-600 hover:bg-gray-50 hover:text-gray-900"
    return rx.el.button(
        rx.icon(icon, class_name="w-6 h-6 mr-3"),
        rx.el.span(label, class_name="text-sm font-medium tracking-wide"),
        class_name=rx.cond(
            NavState.current_page == label,
            f"flex items-center w-full px-4 py-3 rounded-full transition-all duration-200 mb-1 {active_bg}",
            f"flex items-center w-full px-4 py-3 rounded-full transition-all duration-200 mb-1 {inactive_bg}",
        ),
        on_click=lambda: NavState.set_page(label),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("heart-pulse", class_name="w-8 h-8 text-teal-500 mr-2"),
                rx.el.span(
                    "MoodBite",
                    class_name="text-xl font-bold text-gray-800 tracking-tight",
                ),
                class_name="flex items-center px-4 py-6 mb-6",
            ),
            rx.el.nav(
                nav_item("layout-dashboard", "Dashboard"),
                nav_item("smile", "Mood Tracker"),
                nav_item("utensils", "Food Log"),
                nav_item("book-open", "Journal"),
                nav_item("line-chart", "Insights"),
                nav_item("settings", "Settings"),
                class_name="flex flex-col space-y-1",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name="w-72 h-screen bg-white border-r border-gray-200 px-4 shadow-sm hidden md:block flex-shrink-0 sticky top-0",
    )