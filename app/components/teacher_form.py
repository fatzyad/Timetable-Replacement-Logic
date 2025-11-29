import reflex as rx
from app.states.app_state import AppState


def form_input(
    label: str,
    placeholder: str,
    value: str,
    on_change: rx.event.EventType,
    type: str = "text",
) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="block text-sm font-semibold text-gray-700 mb-2"),
        rx.el.input(
            type=type,
            placeholder=placeholder,
            default_value=value,
            on_change=on_change,
            class_name="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 outline-none transition-all bg-gray-50 focus:bg-white",
        ),
        class_name="mb-4",
    )


def teacher_input_form() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "إضافة معلم جديد", class_name="text-2xl font-bold text-gray-800 mb-6"
            ),
            rx.el.div(
                form_input(
                    "اسم المعلم رباعي",
                    "أدخل الاسم كاملاً...",
                    AppState.new_teacher_name,
                    AppState.set_new_teacher_name,
                ),
                rx.el.div(
                    rx.el.div(
                        form_input(
                            "النصاب اليومي (حصص)",
                            "مثال: 4",
                            AppState.new_teacher_load,
                            AppState.set_new_teacher_load,
                            type="number",
                        ),
                        class_name="w-full md:w-1/2",
                    ),
                    rx.el.div(
                        form_input(
                            "أيام عدم التواجد",
                            "YYYY-MM-DD, YYYY-MM-DD",
                            AppState.new_teacher_unavailable_dates,
                            AppState.set_new_teacher_unavailable,
                        ),
                        class_name="w-full md:w-1/2",
                    ),
                    class_name="flex flex-col md:flex-row gap-4",
                ),
                rx.el.button(
                    rx.icon("plus", class_name="w-5 h-5 ml-2"),
                    "حفظ البيانات",
                    on_click=AppState.add_teacher_submit,
                    class_name="w-full md:w-auto mt-4 bg-emerald-600 hover:bg-emerald-700 text-white font-bold py-3 px-8 rounded-lg shadow-lg hover:shadow-xl transition-all flex items-center justify-center",
                ),
                class_name="bg-white p-6 md:p-8 rounded-2xl shadow-sm border border-gray-100",
            ),
            class_name="max-w-3xl mx-auto w-full",
        ),
        class_name="animate-fade-in",
    )