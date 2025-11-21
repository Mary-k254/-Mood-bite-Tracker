import reflex as rx
from app.states.insights_state import InsightsState


def recommendation_card(rec: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(rec["icon"], class_name="w-6 h-6 text-teal-600"),
            class_name="w-10 h-10 rounded-full bg-teal-50 flex items-center justify-center mb-3 flex-shrink-0",
        ),
        rx.el.div(
            rx.el.span(
                rec["category"],
                class_name="text-xs font-bold text-teal-600 uppercase tracking-wider mb-1 block",
            ),
            rx.el.h4(rec["title"], class_name="text-base font-bold text-gray-800 mb-1"),
            rx.el.p(
                rec["description"], class_name="text-sm text-gray-600 leading-relaxed"
            ),
            class_name="flex-1",
        ),
        class_name="flex flex-col items-start p-5 bg-white border border-gray-100 rounded-2xl shadow-sm hover:shadow-md transition-all duration-200 h-full",
    )


def fact_card(fact: dict) -> rx.Component:
    return rx.el.div(
        rx.el.h4(fact["title"], class_name="font-bold mb-2 text-lg"),
        rx.el.p(fact["content"], class_name="text-sm leading-relaxed"),
        class_name=f"p-6 rounded-2xl border-l-4 shadow-sm {fact['color']} hover:opacity-95 transition-opacity",
    )


def insights_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Insights & Analysis",
            class_name="text-2xl font-normal text-gray-800 mb-6 font-['Roboto']",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "Analysis of the Week",
                        class_name="text-sm font-medium text-blue-100 uppercase tracking-wider mb-1",
                    ),
                    rx.el.p(
                        "Mood Stability is improving",
                        class_name="text-2xl font-bold text-white mb-2",
                    ),
                    rx.el.p(
                        "Based on your logs, eating balanced breakfasts correlates with 20% higher mood scores later in the day.",
                        class_name="text-blue-50 text-sm leading-relaxed max-w-xl",
                    ),
                ),
                rx.el.div(
                    rx.icon(
                        "trending-up", class_name="w-16 h-16 text-blue-300 opacity-50"
                    ),
                    class_name="hidden sm:block",
                ),
                class_name="flex justify-between items-center",
            ),
            class_name="bg-gradient-to-r from-blue-600 to-teal-500 rounded-2xl p-8 shadow-lg mb-8",
        ),
        rx.el.div(
            rx.el.h3(
                "AI Recommendations",
                class_name="text-lg font-medium text-gray-800 mb-4",
            ),
            rx.el.div(
                rx.foreach(InsightsState.recommendations, recommendation_card),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8",
            ),
        ),
        rx.el.div(
            rx.el.h3(
                "Did You Know?", class_name="text-lg font-medium text-gray-800 mb-4"
            ),
            rx.el.div(
                rx.foreach(InsightsState.nutrition_facts, fact_card),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-4",
            ),
        ),
        class_name="animate-fade-in pb-8",
    )