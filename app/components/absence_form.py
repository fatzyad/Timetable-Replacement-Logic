import reflex as rx
from app.states.app_state import AppState, Teacher
from app.components.teacher_form import form_input


def status_row(teacher: Teacher) -> rx.Component:
    """Renders a row in the teacher availability status table."""
    is_absent = teacher["id"] == AppState.request_teacher_id
    is_unavailable = teacher["unavailable_dates"].contains(AppState.request_date)
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.div(
                    teacher["name"][0],
                    class_name="w-8 h-8 rounded-full bg-gray-100 text-gray-600 flex items-center justify-center text-xs font-bold ml-2",
                ),
                rx.el.span(teacher["name"], class_name="font-medium text-gray-900"),
                class_name="flex items-center",
            ),
            class_name="px-4 py-3 whitespace-nowrap",
        ),
        rx.el.td(
            rx.cond(
                is_absent,
                rx.el.span(
                    "الغائب",
                    class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800",
                ),
                rx.cond(
                    is_unavailable,
                    rx.el.span(
                        "مشغول (عطلة/غياب)",
                        class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-orange-100 text-orange-800",
                    ),
                    rx.el.span(
                        "متاح",
                        class_name="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-emerald-100 text-emerald-800",
                    ),
                ),
            ),
            class_name="px-4 py-3 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.el.span(
                    teacher["weekly_count"], class_name="font-semibold text-gray-700"
                ),
                rx.el.span(" حصص", class_name="text-xs text-gray-500 mr-1"),
            ),
            class_name="px-4 py-3 whitespace-nowrap",
        ),
        class_name="hover:bg-gray-50 transition-colors border-b border-gray-100 last:border-0",
    )


def teachers_status_table() -> rx.Component:
    """Table showing teachers status for the selected date."""
    return rx.el.div(
        rx.el.h3(
            "حالة المعلمين في التاريخ المحدد",
            class_name="text-lg font-bold text-gray-800 mb-4 flex items-center gap-2",
        ),
        rx.el.div(
            rx.el.table(
                rx.el.thead(
                    rx.el.tr(
                        rx.el.th(
                            "المعلم",
                            class_name="px-4 py-3 text-right text-xs font-semibold text-gray-500 uppercase tracking-wider bg-gray-50 rounded-tr-lg",
                        ),
                        rx.el.th(
                            "الحالة",
                            class_name="px-4 py-3 text-right text-xs font-semibold text-gray-500 uppercase tracking-wider bg-gray-50",
                        ),
                        rx.el.th(
                            "النصاب الحالي",
                            class_name="px-4 py-3 text-right text-xs font-semibold text-gray-500 uppercase tracking-wider bg-gray-50 rounded-tl-lg",
                        ),
                    )
                ),
                rx.el.tbody(
                    rx.foreach(AppState.teachers, status_row),
                    class_name="bg-white divide-y divide-gray-200",
                ),
                class_name="min-w-full divide-y divide-gray-200",
            ),
            class_name="overflow-x-auto rounded-lg border border-gray-200",
        ),
        class_name="mt-8 animate-fade-in",
    )


def absence_request_form() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2(
                "تسجيل طلب غياب وتعويض",
                class_name="text-2xl font-bold text-gray-800 mb-6",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "المعلم الغائب",
                        class_name="block text-sm font-semibold text-gray-700 mb-2",
                    ),
                    rx.el.select(
                        rx.el.option("اختر المعلم...", value=""),
                        rx.foreach(
                            AppState.teachers,
                            lambda t: rx.el.option(t["name"], value=t["id"]),
                        ),
                        value=AppState.request_teacher_id,
                        on_change=AppState.set_request_teacher_id,
                        class_name="w-full px-4 py-3 rounded-lg border border-gray-300 focus:ring-2 focus:ring-emerald-500 focus:border-emerald-500 outline-none transition-all bg-gray-50 focus:bg-white mb-4",
                    ),
                ),
                rx.el.div(
                    rx.el.div(
                        form_input(
                            "تاريخ الغياب",
                            "",
                            AppState.request_date,
                            AppState.set_request_date,
                            type="date",
                        ),
                        class_name="w-full md:w-1/2",
                    ),
                    rx.el.div(
                        form_input(
                            "أرقام الحصص (مفصولة بفواصل)",
                            "مثال: 1, 3",
                            AppState.request_sessions,
                            AppState.set_request_sessions,
                            type="text",
                        ),
                        class_name="w-full md:w-1/2",
                    ),
                    class_name="flex flex-col md:flex-row gap-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon("info", class_name="w-5 h-5 text-blue-500 ml-2 mt-0.5"),
                        rx.el.p(
                            "سيقوم النظام بالبحث تلقائياً عن أنسب معلم بديل بناءً على الجدول والأنصبة.",
                            class_name="text-sm text-blue-700",
                        ),
                        class_name="flex items-start bg-blue-50 p-4 rounded-lg mb-6 border border-blue-100",
                    )
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("search", class_name="w-5 h-5 ml-2"),
                        "البحث عن بديل",
                        on_click=AppState.submit_request,
                        class_name="flex-1 bg-gradient-to-l from-emerald-600 to-teal-600 hover:from-emerald-700 hover:to-teal-700 text-white font-bold py-3 px-6 rounded-xl shadow-md hover:shadow-lg transition-all flex items-center justify-center text-base",
                    ),
                    rx.el.button(
                        rx.icon("flask_conical", class_name="w-5 h-5 ml-2"),
                        "مثال تجريبي",
                        on_click=AppState.fill_example_data,
                        class_name="bg-indigo-100 hover:bg-indigo-200 text-indigo-700 font-semibold py-3 px-6 rounded-xl transition-all flex items-center justify-center",
                    ),
                    rx.el.button(
                        rx.icon("rotate-ccw", class_name="w-5 h-5"),
                        on_click=AppState.reset_request,
                        class_name="bg-gray-100 hover:bg-gray-200 text-gray-600 font-semibold py-3 px-4 rounded-xl transition-all flex items-center justify-center border border-gray-200",
                        title="مسح النموذج",
                    ),
                    class_name="flex flex-col sm:flex-row gap-3 mb-6",
                ),
                rx.cond(
                    AppState.replacement_result,
                    rx.cond(
                        AppState.replacement_result["status"] == "success",
                        rx.el.div(
                            rx.el.h3(
                                "تم العثور على معلم بديل",
                                class_name="text-lg font-bold text-emerald-800 mb-4 border-b border-emerald-100 pb-2 flex items-center gap-2",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.el.p(
                                        "المعلم البديل",
                                        class_name="text-xs font-semibold text-emerald-600 uppercase tracking-wider mb-1",
                                    ),
                                    rx.el.p(
                                        AppState.replacement_result["replacement_name"],
                                        class_name="text-2xl font-bold text-gray-800",
                                    ),
                                    class_name="bg-emerald-50/50 p-4 rounded-lg border border-emerald-100 text-center",
                                ),
                                rx.el.div(
                                    rx.el.p(
                                        "الحصص المطلوبة",
                                        class_name="text-xs font-semibold text-gray-500 uppercase tracking-wider mb-1",
                                    ),
                                    rx.el.p(
                                        AppState.replacement_result["covered_sessions"],
                                        class_name="text-xl font-bold text-gray-700",
                                    ),
                                    class_name="bg-gray-50 p-4 rounded-lg border border-gray-200 text-center",
                                ),
                                class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4",
                            ),
                            rx.el.div(
                                rx.icon(
                                    "square_check",
                                    class_name="w-5 h-5 text-blue-600 ml-2 shrink-0",
                                ),
                                rx.el.div(
                                    rx.el.span(
                                        "سبب الاختيار: ",
                                        class_name="font-bold text-gray-700",
                                    ),
                                    rx.el.span(
                                        AppState.replacement_result["reason"],
                                        class_name="text-gray-600",
                                    ),
                                ),
                                class_name="text-sm bg-blue-50 p-4 rounded-lg text-blue-800 border border-blue-100 flex items-start",
                            ),
                            class_name="mt-6 p-6 bg-white rounded-xl border-2 border-emerald-500/20 animate-fade-in shadow-sm ring-1 ring-emerald-500/10",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.icon(
                                    "badge_alert",
                                    class_name="w-6 h-6 text-red-500 ml-3",
                                ),
                                rx.el.div(
                                    rx.el.h3(
                                        "تعذر العثور على بديل",
                                        class_name="font-bold text-red-800 mb-1",
                                    ),
                                    rx.el.p(
                                        AppState.replacement_result["message"],
                                        class_name="text-red-700",
                                    ),
                                ),
                                class_name="flex items-start",
                            ),
                            class_name="mt-6 p-4 bg-red-50 border border-red-200 rounded-xl animate-fade-in",
                        ),
                    ),
                ),
                rx.cond(AppState.request_date != "", teachers_status_table()),
                class_name="bg-white p-6 md:p-8 rounded-2xl shadow-sm border border-gray-100",
            ),
            class_name="max-w-3xl mx-auto w-full",
        ),
        class_name="animate-fade-in",
    )