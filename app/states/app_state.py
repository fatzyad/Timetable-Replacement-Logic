import reflex as rx
from typing import TypedDict
import logging


class Teacher(TypedDict):
    id: str
    name: str
    daily_load: int
    weekly_count: int
    unavailable_dates: list[str]
    schedule: dict[str, list[int]]


class AppState(rx.State):
    active_tab: str = "teachers"
    teachers: list[Teacher] = [
        {
            "id": "101",
            "name": "أحمد محمد",
            "daily_load": 4,
            "weekly_count": 12,
            "unavailable_dates": [],
            "schedule": {},
        },
        {
            "id": "102",
            "name": "سارة علي",
            "daily_load": 3,
            "weekly_count": 10,
            "unavailable_dates": ["2025-12-02"],
            "schedule": {},
        },
        {
            "id": "103",
            "name": "خالد عمر",
            "daily_load": 2,
            "weekly_count": 8,
            "unavailable_dates": [],
            "schedule": {},
        },
        {
            "id": "104",
            "name": "منى سعيد",
            "daily_load": 3,
            "weekly_count": 15,
            "unavailable_dates": ["2025-12-02", "2025-12-03"],
            "schedule": {},
        },
        {
            "id": "105",
            "name": "يوسف حسن",
            "daily_load": 2,
            "weekly_count": 2,
            "unavailable_dates": [],
            "schedule": {},
        },
    ]
    new_teacher_name: str = ""
    new_teacher_load: str = "0"
    new_teacher_unavailable_dates: str = ""
    request_teacher_id: str = ""
    request_date: str = ""
    request_sessions: str = "1"
    replacement_result: dict[str, str] | None = None

    @rx.event
    def set_active_tab(self, tab: str):
        self.active_tab = tab

    @rx.event
    def set_new_teacher_name(self, name: str):
        self.new_teacher_name = name

    @rx.event
    def set_new_teacher_load(self, load: str):
        self.new_teacher_load = load

    @rx.event
    def set_new_teacher_unavailable(self, dates: str):
        self.new_teacher_unavailable_dates = dates

    @rx.event
    def set_request_teacher_id(self, tid: str):
        self.request_teacher_id = tid
        self.replacement_result = None

    @rx.event
    def set_request_date(self, date: str):
        self.request_date = date
        self.replacement_result = None

    @rx.event
    def set_request_sessions(self, sessions: str):
        self.request_sessions = sessions
        self.replacement_result = None

    @rx.event
    def fill_example_data(self):
        self.request_teacher_id = "101"
        self.request_date = "2025-12-02"
        self.request_sessions = "1, 3"
        self.replacement_result = None
        yield rx.toast("تم تعبئة بيانات تجريبية", position="bottom-center")

    @rx.event
    def reset_request(self):
        self.request_teacher_id = ""
        self.request_date = ""
        self.request_sessions = ""
        self.replacement_result = None
        yield rx.toast("تم مسح النموذج", position="bottom-center")

    @rx.event
    def add_teacher_submit(self):
        if not self.new_teacher_name:
            yield rx.toast("يرجى إدخال اسم المعلم")
            return
        new_id = str(len(self.teachers) + 101)
        raw_dates = self.new_teacher_unavailable_dates.split(",")
        unavailable = [d.strip() for d in raw_dates if d.strip()]
        new_teacher: Teacher = {
            "id": new_id,
            "name": self.new_teacher_name,
            "daily_load": int(self.new_teacher_load or "0"),
            "weekly_count": 0,
            "unavailable_dates": unavailable,
            "schedule": {},
        }
        self.teachers.append(new_teacher)
        self.new_teacher_name = ""
        self.new_teacher_load = "0"
        self.new_teacher_unavailable_dates = ""
        yield rx.toast("تم إضافة المعلم بنجاح", position="top-center", duration=3000)

    @rx.event
    def submit_request(self):
        if not self.request_teacher_id:
            yield rx.toast("يرجى اختيار المعلم الغائب", position="top-center")
            return
        if not self.request_date:
            yield rx.toast("يرجى تحديد تاريخ الغياب", position="top-center")
            return
        sessions_list: list[int] = []
        try:
            raw_items = [
                s.strip() for s in self.request_sessions.split(",") if s.strip()
            ]
            if not raw_items:
                raise ValueError("Empty sessions list")
            sessions_list = sorted([int(s) for s in raw_items])
            if any((s < 1 or s > 12 for s in sessions_list)):
                yield rx.toast(
                    "أرقام الحصص يجب أن تكون صحيحة (1-12)", position="top-center"
                )
                return
            sessions_count = len(sessions_list)
        except ValueError as e:
            logging.exception(f"Error processing request sessions: {e}")
            yield rx.toast(
                "الرجاء إدخال أرقام الحصص مفصولة بفواصل (مثال: 1, 3)",
                position="top-center",
            )
            return
        absent_id = self.request_teacher_id
        target_date = self.request_date
        candidates = [t for t in self.teachers if t["id"] != absent_id]
        available_candidates = [
            t for t in candidates if target_date not in t["unavailable_dates"]
        ]
        if not available_candidates:
            self.replacement_result = {
                "status": "error",
                "message": "لا يوجد معلم بديل متاح في هذا التاريخ",
            }
            return
        free_candidates = [
            t
            for t in available_candidates
            if not t.get("schedule", {}).get(target_date, [])
        ]
        if free_candidates:
            free_candidates.sort(key=lambda x: (x["weekly_count"], x["id"]))
            best_match = free_candidates[0]
            reason = f"متفرغ في هذا اليوم (0 حصص مجدولة) - الحمل الأسبوعي: {best_match['weekly_count']}"
        else:
            available_candidates.sort(key=lambda x: (x["weekly_count"], x["id"]))
            best_match = available_candidates[0]
            reason = f"أقل حمل أسبوعي ({best_match['weekly_count']} حصص)"
            if best_match["weekly_count"] == 0:
                reason = "أقل حمل أسبوعي (0 حصص)"
        self.replacement_result = {
            "status": "success",
            "replacement_name": best_match["name"],
            "replacement_id": best_match["id"],
            "covered_sessions": ", ".join(map(str, sessions_list)),
            "reason": reason,
        }
        for i, teacher in enumerate(self.teachers):
            if teacher["id"] == best_match["id"]:
                updated_teacher = teacher.copy()
                updated_teacher["weekly_count"] += sessions_count
                current_schedule = updated_teacher.get("schedule", {}).copy()
                current_sessions = current_schedule.get(target_date, [])
                updated_sessions = sorted(
                    list(set(current_sessions) | set(sessions_list))
                )
                current_schedule[target_date] = updated_sessions
                updated_teacher["schedule"] = current_schedule
                self.teachers[i] = updated_teacher
                break
        yield rx.toast(
            "تم تحديد البديل وتحديث النصاب", position="top-center", duration=3000
        )

    @rx.event
    def update_weekly_count(self, teacher_id: str, new_count: str):
        try:
            val = int(new_count)
            for i, t in enumerate(self.teachers):
                if t["id"] == teacher_id:
                    updated = t.copy()
                    updated["weekly_count"] = val
                    self.teachers[i] = updated
                    break
            yield rx.toast(
                f"تم تحديث النصاب للمعلم {teacher_id}", position="bottom-center"
            )
        except ValueError as e:
            logging.exception(f"Error updating weekly count: {e}")
            pass