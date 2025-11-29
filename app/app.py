import reflex as rx
from app.components.sidebar import sidebar, mobile_header
from app.components.teacher_form import teacher_input_form
from app.components.absence_form import absence_request_form
from app.components.stats_table import weekly_counts_section
from app.states.app_state import AppState


def main_content() -> rx.Component:
    return rx.el.main(
        rx.cond(
            AppState.active_tab == "teachers",
            teacher_input_form(),
            rx.cond(
                AppState.active_tab == "request",
                absence_request_form(),
                weekly_counts_section(),
            ),
        ),
        class_name="flex-1 p-4 md:p-8 overflow-auto bg-slate-50",
    )


def index() -> rx.Component:
    return rx.el.div(
        mobile_header(),
        rx.el.div(
            sidebar(),
            main_content(),
            class_name="flex flex-row h-screen w-full overflow-hidden",
        ),
        class_name="font-['Cairo'] bg-slate-50 text-right min-h-screen",
        dir="rtl",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/")