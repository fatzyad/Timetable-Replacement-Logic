import reflex as rx
from app.states.app_state import AppState, Teacher


def count_row(teacher: Teacher) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(
                    teacher["name"][0],
                    class_name="w-8 h-8 rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center text-sm font-bold ml-3",
                ),
                rx.el.span(teacher["name"], class_name="font-medium text-gray-900"),
                class_name="flex items-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(
                teacher["daily_load"],
                class_name="px-2 py-1 bg-gray-100 rounded text-sm font-medium text-gray-700",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.input(
                type="number",
                default_value=teacher["weekly_count"].to_string(),
                on_change=lambda val: AppState.update_weekly_count(teacher["id"], val),
                class_name="w-20 px-3 py-1.5 rounded border border-gray-300 focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 outline-none text-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        class_name="hover:bg-gray-50 transition-colors",
    )


def weekly_counts_section() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    "تحديث الأنصبة الأسبوعية",
                    class_name="text-2xl font-bold text-gray-800",
                ),
                rx.el.p(
                    "قم بتحديث عدد الحصص التي درسها كل معلم هذا الأسبوع لضمان عدالة التوزيع.",
                    class_name="text-gray-500 mt-2",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.table(
                    rx.el.thead(
                        rx.el.tr(
                            rx.el.th(
                                "المعلم",
                                class_name="px-6 py-3 text-right text-sm font-semibold text-gray-600 bg-gray-50 rounded-tr-lg",
                            ),
                            rx.el.th(
                                "النصاب اليومي",
                                class_name="px-6 py-3 text-right text-sm font-semibold text-gray-600 bg-gray-50",
                            ),
                            rx.el.th(
                                "الحصص المنفذة (أسبوعي)",
                                class_name="px-6 py-3 text-right text-sm font-semibold text-gray-600 bg-gray-50 rounded-tl-lg",
                            ),
                        )
                    ),
                    rx.el.tbody(
                        rx.foreach(AppState.teachers, count_row),
                        class_name="divide-y divide-gray-200 bg-white",
                    ),
                    class_name="min-w-full",
                ),
                class_name="overflow-x-auto rounded-lg border border-gray-200 shadow-sm",
            ),
            class_name="max-w-4xl mx-auto w-full bg-white p-6 md:p-8 rounded-2xl shadow-sm border border-gray-100",
        ),
        class_name="animate-fade-in",
    )