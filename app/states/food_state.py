import reflex as rx
from typing import TypedDict
from datetime import datetime
import random


class FoodItem(TypedDict):
    id: str
    name: str
    category: str
    emoji: str


class FoodLogItem(TypedDict):
    food: FoodItem
    portion: str
    added_at: str


class FoodLogEntry(TypedDict):
    date: str
    time: str
    items: list[FoodLogItem]


class FoodStats(TypedDict):
    food_name: str
    count: int
    avg_mood: float


INITIAL_FOODS: list[FoodItem] = [
    {"id": "f1", "name": "Apple", "category": "Fruits", "emoji": "🍎"},
    {"id": "f2", "name": "Banana", "category": "Fruits", "emoji": "🍌"},
    {"id": "f3", "name": "Orange", "category": "Fruits", "emoji": "🍊"},
    {"id": "f4", "name": "Berries", "category": "Fruits", "emoji": "🍓"},
    {"id": "f5", "name": "Grapes", "category": "Fruits", "emoji": "🍇"},
    {"id": "f6", "name": "Mango", "category": "Fruits", "emoji": "🥭"},
    {"id": "f7", "name": "Pineapple", "category": "Fruits", "emoji": "🍍"},
    {"id": "f8", "name": "Peach", "category": "Fruits", "emoji": "🍑"},
    {"id": "v1", "name": "Carrot", "category": "Vegetables", "emoji": "🥕"},
    {"id": "v2", "name": "Broccoli", "category": "Vegetables", "emoji": "🥦"},
    {"id": "v3", "name": "Spinach", "category": "Vegetables", "emoji": "🍃"},
    {"id": "v4", "name": "Lettuce", "category": "Vegetables", "emoji": "🥬"},
    {"id": "v5", "name": "Cucumber", "category": "Vegetables", "emoji": "🥒"},
    {"id": "v6", "name": "Tomato", "category": "Vegetables", "emoji": "🍅"},
    {"id": "v7", "name": "Potato", "category": "Vegetables", "emoji": "🥔"},
    {"id": "v8", "name": "Onion", "category": "Vegetables", "emoji": "🧅"},
    {"id": "p1", "name": "Chicken", "category": "Proteins", "emoji": "🍗"},
    {"id": "p2", "name": "Beef", "category": "Proteins", "emoji": "🥩"},
    {"id": "p3", "name": "Pork", "category": "Proteins", "emoji": "🍖"},
    {"id": "p4", "name": "Fish", "category": "Proteins", "emoji": "🐟"},
    {"id": "p5", "name": "Tofu", "category": "Proteins", "emoji": "🧊"},
    {"id": "p6", "name": "Eggs", "category": "Proteins", "emoji": "🥚"},
    {"id": "p7", "name": "Beans", "category": "Proteins", "emoji": "🫘"},
    {"id": "p8", "name": "Nuts", "category": "Proteins", "emoji": "🥜"},
    {"id": "g1", "name": "Rice", "category": "Grains", "emoji": "🍚"},
    {"id": "g2", "name": "Bread", "category": "Grains", "emoji": "🍞"},
    {"id": "g3", "name": "Pasta", "category": "Grains", "emoji": "🍝"},
    {"id": "g4", "name": "Oats", "category": "Grains", "emoji": "🥣"},
    {"id": "g5", "name": "Quinoa", "category": "Grains", "emoji": "🌾"},
    {"id": "g6", "name": "Bagel", "category": "Grains", "emoji": "🥯"},
    {"id": "d1", "name": "Milk", "category": "Dairy", "emoji": "🥛"},
    {"id": "d2", "name": "Cheese", "category": "Dairy", "emoji": "🧀"},
    {"id": "d3", "name": "Yogurt", "category": "Dairy", "emoji": "🥛"},
    {"id": "d4", "name": "Butter", "category": "Dairy", "emoji": "🧈"},
    {"id": "s1", "name": "Chips", "category": "Snacks", "emoji": "🍟"},
    {"id": "s2", "name": "Chocolate", "category": "Snacks", "emoji": "🍫"},
    {"id": "s3", "name": "Cookie", "category": "Snacks", "emoji": "🍪"},
    {"id": "s4", "name": "Popcorn", "category": "Snacks", "emoji": "🍿"},
    {"id": "s5", "name": "Ice Cream", "category": "Snacks", "emoji": "🍦"},
    {"id": "b1", "name": "Water", "category": "Beverages", "emoji": "💧"},
    {"id": "b2", "name": "Coffee", "category": "Beverages", "emoji": "☕"},
    {"id": "b3", "name": "Tea", "category": "Beverages", "emoji": "🍵"},
    {"id": "b4", "name": "Soda", "category": "Beverages", "emoji": "🥤"},
    {"id": "b5", "name": "Juice", "category": "Beverages", "emoji": "🧃"},
]


class FoodState(rx.State):
    food_database: list[FoodItem] = INITIAL_FOODS
    categories: list[str] = [
        "All",
        "Fruits",
        "Vegetables",
        "Proteins",
        "Grains",
        "Dairy",
        "Snacks",
        "Beverages",
    ]
    selected_category: str = "All"
    search_query: str = ""
    current_meal: list[FoodLogItem] = []
    favorites: list[str] = []
    food_logs: list[FoodLogEntry] = [
        {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": "08:00",
            "items": [
                {"food": INITIAL_FOODS[1], "portion": "Medium", "added_at": "08:00"},
                {"food": INITIAL_FOODS[40], "portion": "Large", "added_at": "08:00"},
            ],
        }
    ]

    @rx.var
    def filtered_foods(self) -> list[FoodItem]:
        foods = self.food_database
        if self.selected_category != "All":
            foods = [f for f in foods if f["category"] == self.selected_category]
        if self.search_query:
            query = self.search_query.lower()
            foods = [f for f in foods if query in f["name"].lower()]
        return foods

    @rx.event
    def set_category(self, category: str):
        self.selected_category = category

    @rx.event
    def set_search(self, query: str):
        self.search_query = query

    @rx.event
    def add_to_meal(self, food: FoodItem):
        self.current_meal.append(
            {
                "food": food,
                "portion": "Medium",
                "added_at": datetime.now().strftime("%H:%M"),
            }
        )

    @rx.event
    def remove_from_meal(self, index: int):
        self.current_meal.pop(index)

    @rx.event
    def update_portion(self, index: int, portion: str):
        self.current_meal[index]["portion"] = portion

    @rx.event
    def toggle_favorite(self, food_id: str):
        if food_id in self.favorites:
            self.favorites.remove(food_id)
        else:
            self.favorites.append(food_id)

    @rx.event
    def submit_log(self):
        if not self.current_meal:
            return rx.toast("Please add foods to your meal first.", duration=3000)
        new_entry: FoodLogEntry = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "time": datetime.now().strftime("%H:%M"),
            "items": self.current_meal,
        }
        self.food_logs.append(new_entry)
        self.current_meal = []
        return rx.toast("Food log saved successfully!", duration=3000)

    @rx.var
    def top_consumed_foods(self) -> list[dict]:
        counts = {}
        for entry in self.food_logs:
            for item in entry["items"]:
                name = item["food"]["name"]
                counts[name] = counts.get(name, 0) + 1
        sorted_items = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:5]
        return [{"name": k, "count": v} for k, v in sorted_items]