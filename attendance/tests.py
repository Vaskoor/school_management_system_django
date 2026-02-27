from datetime import date

from django.test import TestCase

from course.models import Course
from students.models import Student
from attendance.models import AttendanceSession, AttendanceRecord


def make_student(i=1, classroom=None):
    course = classroom or Course.objects.create(course_name="Grade 5")
    return Student.objects.create(
        admission_no=i,
        date_of_admission=date(2026, 1, 1),
        first_name="Student",
        last_name=str(i),
        gender="M",
        date_of_birth=date(2014, 1, 1),
        current_class=course,
    )


class AttendanceMathTest(TestCase):
    def test_session_counts(self):
        s = make_student(1)
        sess = AttendanceSession.objects.create(classroom="5", session_date=date(2026, 3, 2))
        AttendanceRecord.objects.create(session=sess, student=s, status=AttendanceRecord.PRESENT)
        self.assertEqual(sess.present_count, 1)
        self.assertEqual(sess.absent_count, 0)
