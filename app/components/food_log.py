import reflex as rx
from app.states.food_state import FoodState, FoodItem, FoodLogItem
from app.components.charts import (
    mood_trend_chart,
    food_frequency_chart,
    insights_preview,
)


def category_chip(category: str) -> rx.Component:
    is_selected = FoodState.selected_category == category
    return rx.el.button(
        category,
        on_click=lambda: FoodState.set_category(category),
        class_name=rx.cond(
            is_selected,
            "px-4 py-2 rounded-full text-sm font-medium bg-teal-100 text-teal-700 border border-teal-200 whitespace-nowrap transition-colors",
            "px-4 py-2 rounded-full text-sm font-medium bg-white text-gray-600 border border-gray-200 hover:bg-gray-50 whitespace-nowrap transition-colors",
        ),
    )


def food_item_card(food: FoodItem) -> rx.Component:
    return rx.el.button(
        rx.el.div(
            rx.el.span(food["emoji"], class_name="text-3xl mb-2"),
            rx.el.span(
                food["name"], class_name="text-sm font-medium text-gray-700 text-center"
            ),
            class_name="flex flex-col items-center justify-center",
        ),
        on_click=lambda: FoodState.add_to_meal(food),
        class_name="p-4 bg-white border border-gray-100 rounded-xl hover:shadow-md hover:border-teal-200 transition-all active:scale-95 aspect-square flex flex-col items-center justify-center",
    )


def search_bar() -> rx.Component:
    return rx.el.div(
        rx.icon(
            "search",
            class_name="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-5 h-5",
        ),
        rx.el.input(
            placeholder="Search foods...",
            on_change=FoodState.set_search,
            class_name="w-full pl-10 pr-4 py-3 bg-white border border-gray-200 rounded-xl focus:outline-none focus:ring-2 focus:ring-teal-500 focus:border-transparent shadow-sm",
        ),
        class_name="relative w-full mb-4",
    )


def meal_item_row(item: FoodLogItem, index: int) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.span(item["food"]["emoji"], class_name="text-xl mr-3"),
            rx.el.div(
                rx.el.span(
                    item["food"]["name"],
                    class_name="text-sm font-medium text-gray-800 block",
                ),
                rx.el.span(
                    item["food"]["category"], class_name="text-xs text-gray-400 block"
                ),
                class_name="flex flex-col",
            ),
            class_name="flex items-center flex-1",
        ),
        rx.el.div(
            rx.el.select(
                rx.el.option("Small", value="Small"),
                rx.el.option("Medium", value="Medium"),
                rx.el.option("Large", value="Large"),
                value=item["portion"],
                on_change=lambda v: FoodState.update_portion(index, v),
                class_name="text-xs border-gray-200 rounded-lg py-1 px-2 mr-2 focus:ring-teal-500 focus:border-teal-500",
            ),
            rx.el.button(
                rx.icon("x", class_name="w-4 h-4 text-gray-400 hover:text-red-500"),
                on_click=lambda: FoodState.remove_from_meal(index),
                class_name="p-1 rounded-full hover:bg-gray-100",
            ),
            class_name="flex items-center",
        ),
        class_name="flex items-center justify-between p-3 bg-white border border-gray-100 rounded-xl mb-2",
    )


def current_meal_panel() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3("Your Plate", class_name="text-lg font-medium text-gray-800"),
            rx.el.span(
                rx.cond(
                    FoodState.current_meal.length() > 0,
                    f"{FoodState.current_meal.length()} items",
                    "Empty",
                ),
                class_name="text-xs font-medium text-gray-500 bg-gray-100 px-2 py-1 rounded-full",
            ),
            class_name="flex items-center justify-between mb-4",
        ),
        rx.cond(
            FoodState.current_meal.length() > 0,
            rx.el.div(
                rx.foreach(
                    FoodState.current_meal, lambda item, idx: meal_item_row(item, idx)
                ),
                class_name="flex flex-col max-h-[400px] overflow-y-auto pr-1 mb-4",
            ),
            rx.el.div(
                rx.icon("utensils", class_name="w-12 h-12 text-gray-200 mb-3"),
                rx.el.p(
                    "Tap foods to add them to your meal",
                    class_name="text-sm text-gray-400 text-center",
                ),
                class_name="flex flex-col items-center justify-center py-12 border-2 border-dashed border-gray-100 rounded-xl mb-4",
            ),
        ),
        rx.el.button(
            "Log Meal",
            on_click=FoodState.submit_log,
            disabled=FoodState.current_meal.length() == 0,
            class_name=rx.cond(
                FoodState.current_meal.length() > 0,
                "w-full py-3 bg-teal-500 text-white font-medium rounded-xl shadow-lg hover:bg-teal-600 hover:shadow-xl transition-all transform active:scale-95",
                "w-full py-3 bg-gray-200 text-gray-400 font-medium rounded-xl cursor-not-allowed",
            ),
        ),
        class_name="bg-gray-50 p-6 rounded-2xl border border-gray-100 sticky top-4",
    )


def food_log_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Food Log",
            class_name="text-2xl font-normal text-gray-800 mb-6 font-['Roboto']",
        ),
        rx.el.div(
            rx.el.div(insights_preview(), class_name="col-span-1 lg:col-span-2"),
            mood_trend_chart(),
            food_frequency_chart(),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8",
        ),
        rx.el.div(
            rx.el.div(
                search_bar(),
                rx.el.div(
                    rx.foreach(FoodState.categories, category_chip),
                    class_name="flex gap-2 overflow-x-auto pb-4 mb-2 hide-scrollbar",
                ),
                rx.el.div(
                    rx.foreach(FoodState.filtered_foods, food_item_card),
                    class_name="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-4",
                ),
                class_name="bg-white p-6 rounded-2xl shadow-sm border border-gray-100",
            ),
            rx.el.div(current_meal_panel(), class_name="mt-6 lg:mt-0"),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-6",
        ),
        class_name="animate-fade-in",
    )