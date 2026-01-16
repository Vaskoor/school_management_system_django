from django.contrib import admin

from .models import Exam, ExamResult


class ExamResultInline(admin.TabularInline):
    model = ExamResult
    extra = 0


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ("name", "term", "academic_year", "held_on")
    list_filter = ("term", "academic_year")
    inlines = [ExamResultInline]


@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):
    list_display = ("exam", "student", "course", "marks", "full_marks", "percent", "grade")
    list_filter = ("exam__term", "course")
