import reflex as rx
from app.states.settings_state import SettingsState


def setting_toggle(
    label: str, description: str, is_checked: bool, on_change: rx.event.EventType
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h4(label, class_name="text-base font-medium text-gray-800"),
            rx.el.p(description, class_name="text-sm text-gray-500"),
        ),
        rx.el.label(
            rx.el.input(
                type="checkbox",
                checked=is_checked,
                on_change=on_change,
                class_name="sr-only peer",
            ),
            rx.el.div(
                class_name="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-teal-300 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-teal-600"
            ),
            class_name="relative inline-flex items-center cursor-pointer",
        ),
        class_name="flex items-center justify-between py-4 border-b border-gray-100 last:border-0",
    )


def settings_page() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            "Settings",
            class_name="text-2xl font-normal text-gray-800 mb-6 font-['Roboto']",
        ),
        rx.el.div(
            rx.el.h3(
                "Privacy & Data", class_name="text-lg font-medium text-gray-800 mb-4"
            ),
            rx.el.div(
                setting_toggle(
                    "Notifications",
                    "Receive daily reminders to log your mood and meals",
                    SettingsState.notifications_enabled,
                    SettingsState.toggle_notifications,
                ),
                setting_toggle(
                    "Anonymous Data Sharing",
                    "Contribute anonymous data to help improve research",
                    SettingsState.data_sharing,
                    SettingsState.toggle_data_sharing,
                ),
                class_name="bg-white px-6 rounded-2xl shadow-sm border border-gray-100 mb-6",
            ),
        ),
        rx.el.div(
            rx.el.h3(
                "Data Management", class_name="text-lg font-medium text-gray-800 mb-4"
            ),
            rx.el.div(
                rx.el.p(
                    "Download all your logged data in JSON format.",
                    class_name="text-sm text-gray-600 mb-4",
                ),
                rx.el.button(
                    rx.icon("download", class_name="w-4 h-4 mr-2"),
                    "Export My Data",
                    on_click=SettingsState.export_data,
                    class_name="flex items-center px-5 py-2.5 bg-white border border-gray-300 text-gray-700 font-medium rounded-lg hover:bg-gray-50 transition-colors shadow-sm",
                ),
                class_name="bg-white p-6 rounded-2xl shadow-sm border border-gray-100 mb-8",
            ),
        ),
        rx.el.div(
            rx.el.h3(
                "Crisis Resources",
                class_name="text-lg font-medium text-red-600 mb-4 flex items-center gap-2",
            ),
            rx.el.div(
                rx.el.p(
                    "If you are in immediate danger, please call emergency services.",
                    class_name="text-sm text-gray-700 mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.h4(
                            "National Suicide Prevention Lifeline (USA)",
                            class_name="font-bold text-gray-800",
                        ),
                        rx.el.a(
                            "988",
                            href="tel:988",
                            class_name="text-teal-600 font-bold hover:underline",
                        ),
                    ),
                    rx.el.div(
                        rx.el.h4(
                            "Crisis Text Line", class_name="font-bold text-gray-800"
                        ),
                        rx.el.p("Text HOME to 741741", class_name="text-gray-600"),
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                ),
                class_name="bg-red-50 p-6 rounded-2xl border border-red-100",
            ),
        ),
        class_name="animate-fade-in pb-8",
    )