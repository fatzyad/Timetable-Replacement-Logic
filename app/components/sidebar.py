import reflex as rx
from app.states.app_state import AppState


def sidebar_item(text: str, icon: str, tab_name: str) -> rx.Component:
    return rx.el.button(
        rx.icon(icon, class_name="w-5 h-5 ml-3"),
        rx.el.span(text, class_name="font-medium"),
        on_click=lambda: AppState.set_active_tab(tab_name),
        class_name=rx.cond(
            AppState.active_tab == tab_name,
            "flex items-center w-full p-3 rounded-xl bg-emerald-600 text-white shadow-md transition-all",
            "flex items-center w-full p-3 rounded-xl text-gray-600 hover:bg-emerald-50 hover:text-emerald-700 transition-all",
        ),
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("school", class_name="w-8 h-8 text-emerald-600 ml-3"),
                rx.el.h1("نظام البدائل", class_name="text-xl font-bold text-gray-800"),
                class_name="flex items-center mb-10 px-2",
            ),
            rx.el.nav(
                sidebar_item("إدارة المعلمين", "users", "teachers"),
                sidebar_item("طلب تعويض", "calendar-plus", "request"),
                sidebar_item("تحديث الأنصبة", "bar-chart-3", "counts"),
                class_name="space-y-2",
            ),
            class_name="p-6",
        ),
        class_name="w-64 bg-white border-l border-gray-200 min-h-screen hidden md:block shrink-0",
    )


def mobile_header() -> rx.Component:
    """Displayed only on mobile instead of sidebar"""
    return rx.el.div(
        rx.el.h1("نظام البدائل", class_name="text-lg font-bold text-emerald-800"),
        rx.el.div(
            rx.el.button(
                rx.icon("users"),
                on_click=lambda: AppState.set_active_tab("teachers"),
                class_name="p-2 text-emerald-700",
            ),
            rx.el.button(
                rx.icon("calendar-plus"),
                on_click=lambda: AppState.set_active_tab("request"),
                class_name="p-2 text-emerald-700",
            ),
            rx.el.button(
                rx.icon("bar-chart-3"),
                on_click=lambda: AppState.set_active_tab("counts"),
                class_name="p-2 text-emerald-700",
            ),
            class_name="flex gap-2",
        ),
        class_name="md:hidden bg-white p-4 border-b flex justify-between items-center sticky top-0 z-50",
    )