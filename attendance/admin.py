from django.contrib import admin

from .models import AttendanceRecord, AttendanceSession


class AttendanceRecordInline(admin.TabularInline):
    model = AttendanceRecord
    extra = 0


@admin.register(AttendanceSession)
class AttendanceSessionAdmin(admin.ModelAdmin):
    list_display = ("classroom", "session_date", "taken_by", "present_count", "absent_count")
    list_filter = ("classroom", "session_date")
    inlines = [AttendanceRecordInline]


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ("student", "session", "status", "remark")
    list_filter = ("status", "session__classroom")
    search_fields = ("student__first_name", "student__last_name", "student__admission_no")
