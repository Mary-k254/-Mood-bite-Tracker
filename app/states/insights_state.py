import reflex as rx
from typing import TypedDict
import random


class Recommendation(TypedDict):
    title: str
    description: str
    category: str
    icon: str


class InsightItem(TypedDict):
    title: str
    value: str
    description: str
    trend: str


class InsightsState(rx.State):
    recommendations: list[Recommendation] = [
        {
            "title": "Boost Serotonin",
            "description": "Try adding walnuts and salmon to your diet to improve mood regulation naturally.",
            "category": "Nutrition",
            "icon": "utensils",
        },
        {
            "title": "Mindful Eating",
            "description": "Take 5 deep breaths before your next meal to activate your parasympathetic nervous system.",
            "category": "Habit",
            "icon": "brain",
        },
        {
            "title": "Hydration Check",
            "description": "Your mood dips around 3 PM. Try drinking a glass of water instead of coffee.",
            "category": "Health",
            "icon": "droplet",
        },
    ]
    daily_insight: InsightItem = {
        "title": "Mood Stability",
        "value": "High",
        "description": "Your mood has been more stable on days you eat protein for breakfast.",
        "trend": "up",
    }
    nutrition_facts: list[dict] = [
        {
            "title": "The Gut-Brain Axis",
            "content": "95% of your serotonin is produced in your gastrointestinal tract. Your gut health directly impacts your emotional state.",
            "color": "bg-blue-50 text-blue-800 border-blue-200",
        },
        {
            "title": "Omega-3s & Mood",
            "content": "Omega-3 fatty acids found in fish, flaxseeds, and walnuts are essential for brain health and may help reduce symptoms of anxiety.",
            "color": "bg-teal-50 text-teal-800 border-teal-200",
        },
        {
            "title": "Sugar Crash",
            "content": "High sugar intake can lead to a spike in energy followed by a crash, often resulting in irritability and fatigue.",
            "color": "bg-orange-50 text-orange-800 border-orange-200",
        },
    ]

    @rx.event
    async def refresh_insights(self):
        pass