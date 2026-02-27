from django.test import SimpleTestCase

from exams.grading import letter_grade, gpa, is_pass


class GradingTest(SimpleTestCase):
    def test_band_boundaries(self):
        self.assertEqual(letter_grade(90)["grade"], "A+")
        self.assertEqual(letter_grade(80)["grade"], "A")
        self.assertEqual(letter_grade(35)["grade"], "D")
        self.assertEqual(letter_grade(34.9)["grade"], "E")
        self.assertEqual(letter_grade(0)["gp"], 0.0)

    def test_gpa_and_pass(self):
        self.assertEqual(gpa({"Math": 90, "Science": 80}), 3.8)
        self.assertTrue(is_pass({"Math": 40, "Science": 50}))
        self.assertFalse(is_pass({"Math": 34, "Science": 50}))
