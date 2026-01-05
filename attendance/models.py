from datetime import date, timedelta

from django.db import models
from django.utils import timezone

from students.models import Student


class AttendanceSession(models.Model):
    # one homeroom session per class per day
    CLASSROOMS = [
        ("NUR", "Nursery"), ("LKG", "Lower KG"), ("UKG", "Upper KG"),
        ("1", "Grade 1"), ("2", "Grade 2"), ("3", "Grade 3"),
        ("4", "Grade 4"), ("5", "Grade 5"), ("6", "Grade 6"),
        ("7", "Grade 7"), ("8", "Grade 8"), ("9", "Grade 9"), ("10", "Grade 10"),
    ]
    classroom = models.CharField(max_length=3, choices=CLASSROOMS)
    session_date = models.DateField(default=timezone.now)
    taken_by = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("classroom", "session_date")
        ordering = ["-session_date", "classroom"]

    def __str__(self):
        return "%s - %s" % (self.classroom, self.session_date)

    @property
    def present_count(self):
        return self.records.filter(status=AttendanceRecord.PRESENT).count()

    @property
    def absent_count(self):
        return self.records.filter(status=AttendanceRecord.ABSENT).count()


class AttendanceRecord(models.Model):
    PRESENT = "P"
    ABSENT = "A"
    LATE = "L"
    EXCUSED = "E"
    STATUS = [
        (PRESENT, "Present"), (ABSENT, "Absent"),
        (LATE, "Late"), (EXCUSED, "Excused"),
    ]
    session = models.ForeignKey(AttendanceSession, related_name="records", on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    status = models.CharField(max_length=1, choices=STATUS, default=PRESENT)
    remark = models.CharField(max_length=200, blank=True)

    class Meta:
        unique_together = ("session", "student")

    def __str__(self):
        return "%s %s" % (self.student, self.get_status_display())


def month_matrix(year, month):
    # rows of (date, present, absent, total) for a monthly register
    rows = []
    if month < 12:
        days = (date(year, month + 1, 1) - date(year, month, 1)).days
    else:
        days = (date(year + 1, 1, 1) - date(year, 12, 1)).days
    for i in range(days):
        d = date(year, month, 1) + timedelta(days=i)
        sessions = AttendanceSession.objects.filter(session_date=d)
        present = sum(s.present_count for s in sessions)
        total = sum(s.records.count() for s in sessions)
        rows.append((d, present, total - present, total))
    return rows
