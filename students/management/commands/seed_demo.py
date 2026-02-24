from datetime import date, timedelta

from django.core.management.base import BaseCommand

from attendance.models import AttendanceSession, AttendanceRecord
from course.models import Course
from exams.models import Exam, ExamResult
from notices.models import Notice
from students.models import Student


class Command(BaseCommand):
    help = "Seed a month of demo attendance, one exam and notices"

    def add_arguments(self, parser):
        parser.add_argument("--classroom", default="5")
        parser.add_argument("--month", type=int, default=5)

    def handle(self, *args, **options):
        course, _ = Course.objects.get_or_create(
            course_name="Grade 5", defaults={"course_description": "demo section"}
        )
        students = list(Student.objects.filter(current_class=course))
        if not students:
            self.stderr.write("no students in the classroom; create students first")
            return
        classroom = options["classroom"]
        year, month = 2026, options["month"]
        made = 0
        day = date(year, month, 1)
        while day.month == month:
            if day.weekday() != 5:  # Saturday holiday in Nepal
                sess, _ = AttendanceSession.objects.get_or_create(
                    classroom=classroom, session_date=day, defaults={"taken_by": "demo"}
                )
                for i, s in enumerate(students):
                    status = AttendanceRecord.ABSENT if (day.day + i) % 11 == 0 else AttendanceRecord.PRESENT
                    AttendanceRecord.objects.get_or_create(
                        session=sess, student=s, defaults={"status": status}
                    )
                made += 1
            day += timedelta(days=1)
        exam, _ = Exam.objects.get_or_create(
            name="Unit Test", term="second", academic_year="2082-83",
            defaults={"held_on": date(year, month, 15)},
        )
        for s in students:
            ExamResult.objects.get_or_create(
                exam=exam, student=s, course=course, defaults={"marks": 82, "full_marks": 100}
            )
        Notice.objects.create(title="Unit Test results published", audience="students")
        self.stdout.write("seeded %d sessions, 1 exam, notices" % made)
