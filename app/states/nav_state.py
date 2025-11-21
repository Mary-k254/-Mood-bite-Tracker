import reflex as rx


class NavState(rx.State):
    current_page: str = "Dashboard"

    @rx.event
    def set_page(self, page: str):
        self.current_page = page