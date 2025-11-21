import reflex as rx
from app.states.mood_state import MoodState
from app.states.food_state import FoodState


def mood_trend_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Mood Trends (Last 7 Days)",
            class_name="text-lg font-medium text-gray-800 mb-4",
        ),
        rx.recharts.line_chart(
            rx.recharts.cartesian_grid(stroke_dasharray="3 3", vertical=False),
            rx.recharts.x_axis(data_key="date", font_size=12),
            rx.recharts.y_axis(domain=[0, 10], font_size=12),
            rx.recharts.tooltip(),
            rx.recharts.line(
                data_key="score",
                stroke="#14B8A6",
                stroke_width=3,
                dot=True,
                type_="monotone",
                name="Mood Score",
            ),
            data=MoodState.entries,
            height=250,
            width="100%",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-sm border border-gray-100",
    )


def food_frequency_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Most Frequent Foods", class_name="text-lg font-medium text-gray-800 mb-4"
        ),
        rx.recharts.bar_chart(
            rx.recharts.cartesian_grid(stroke_dasharray="3 3", vertical=False),
            rx.recharts.x_axis(data_key="name", font_size=10, interval=0),
            rx.recharts.y_axis(allow_decimals=False, font_size=12),
            rx.recharts.tooltip(),
            rx.recharts.bar(
                data_key="count",
                fill="#F59E0B",
                radius=[4, 4, 0, 0],
                name="Times Eaten",
            ),
            data=FoodState.top_consumed_foods,
            height=250,
            width="100%",
        ),
        class_name="bg-white p-6 rounded-2xl shadow-sm border border-gray-100",
    )


def correlation_card(
    food_name: str, correlation_score: float, message: str
) -> rx.Component:
    """
    A card showing the correlation between a food and mood.
    correlation_score: -1.0 to 1.0 (or scaled 0-10 for simplicity in text)
    """
    return rx.el.div(
        rx.el.div(
            rx.icon("trending-up", class_name="w-5 h-5 text-teal-500"),
            class_name="p-2 bg-teal-50 rounded-lg mr-3",
        ),
        rx.el.div(
            rx.el.p(
                f"When you eat {food_name}...",
                class_name="text-sm font-medium text-gray-600",
            ),
            rx.el.p(message, class_name="text-base font-bold text-gray-800"),
        ),
        class_name="flex items-center p-4 bg-white rounded-xl border border-gray-100 shadow-sm hover:shadow-md transition-shadow",
    )


def insights_preview() -> rx.Component:
    return rx.el.div(
        rx.el.h3("Daily Insights", class_name="text-lg font-medium text-gray-800 mb-4"),
        rx.el.div(
            correlation_card("Berries", 0.8, "Your mood is 15% higher"),
            correlation_card("Coffee", -0.2, "Anxiety increases slightly"),
            class_name="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-6",
        ),
        class_name="mb-2",
    )