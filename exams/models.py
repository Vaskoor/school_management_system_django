from django.db import models

from students.models import Student
from course.models import Course

from .grading import letter_grade


class Exam(models.Model):
    TERMS = [("first", "First Terminal"), ("second", "Second Terminal"), ("final", "Final")]
    name = models.CharField(max_length=120)
    term = models.CharField(max_length=10, choices=TERMS)
    academic_year = models.CharField(max_length=9, help_text="e.g. 2082-83 (Bikram Sambat fiscal year)")
    held_on = models.DateField()

    class Meta:
        ordering = ["-held_on"]

    def __str__(self):
        return "%s (%s, %s)" % (self.name, self.term, self.academic_year)


class ExamResult(models.Model):
    exam = models.ForeignKey(Exam, related_name="results", on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    marks = models.DecimalField(max_digits=5, decimal_places=2)
    full_marks = models.DecimalField(max_digits=5, decimal_places=2, default=100)

    class Meta:
        unique_together = ("exam", "student", "course")

    @property
    def percent(self):
        if not self.full_marks:
            return 0.0
        return float(self.marks) / float(self.full_marks) * 100

    @property
    def grade(self):
        return letter_grade(self.percent)["grade"]
