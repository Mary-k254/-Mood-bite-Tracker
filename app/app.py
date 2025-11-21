import reflex as rx
from app.states.nav_state import NavState
from app.components.sidebar import sidebar
from app.components.date_selector import date_selector
from app.components.mood_tracker import mood_tracker
from app.components.food_log import food_log_page
from app.components.journal import journal_page
from app.components.insights import insights_page
from app.components.settings import settings_page
from app.pages.dashboard import dashboard_page


def main_content() -> rx.Component:
    return rx.el.div(
        rx.el.header(
            rx.el.div(
                rx.el.h1(
                    NavState.current_page,
                    class_name="text-3xl font-normal text-gray-800 font-['Roboto'] tracking-tight",
                ),
                date_selector(),
                class_name="flex flex-col md:flex-row md:justify-between md:items-center w-full mb-8 gap-4",
            ),
            class_name="w-full",
        ),
        rx.el.main(
            rx.match(
                NavState.current_page,
                ("Dashboard", dashboard_page()),
                ("Mood Tracker", mood_tracker()),
                ("Food Log", food_log_page()),
                ("Journal", journal_page()),
                ("Insights", insights_page()),
                ("Settings", settings_page()),
                dashboard_page(),
            ),
            class_name="w-full max-w-5xl mx-auto",
        ),
        class_name="flex-1 p-6 md:p-8 overflow-y-auto bg-gray-50/50 min-h-screen",
    )


def index() -> rx.Component:
    return rx.el.div(
        sidebar(),
        main_content(),
        class_name="flex w-full min-h-screen font-['Roboto'] text-gray-600 bg-gray-50",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")