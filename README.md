# School Management System

A Django-based school administration platform built around the Django admin:
students, courses, teachers, fees — plus attendance, examinations with
SEE-style grading, and notices for the school community.

## Modules

- **Students, Courses, Teachers** — core records managed in the Django admin
  with fee summaries and role-based signup/login
- **Attendance** — daily homeroom sessions per classroom with present/absent/
  late/excused states, a monthly register view, and per-session counts
- **Examinations** — terminal exams tied to the Bikram Sambat academic year,
  marks entry per course, and letter grading on the SEE band table
  (A+ 4.0 down to E) with GPA and pass computation
- **Notices** — audience-targeted announcements with publish and expiry times
- **Demo seeding** — `python manage.py seed_demo --classroom 5 --month 5`
  fills one month of attendance (Saturday holidays respected), an exam and
  notices

## Grading bands

| Percent | Grade | Grade point | Descriptor |
|---------|-------|-------------|------------|
| 90-100  | A+    | 4.0         | Outstanding |
| 80-89   | A     | 3.6         | Excellent |
| 70-79   | B+    | 3.2         | Very Good |
| 60-69   | B     | 2.8         | Good |
| 50-59   | C+    | 2.4         | Satisfactory |
| 40-49   | C     | 2.0         | Sufficient |
| 35-39   | D     | 1.6         | Insufficient |
| 0-34    | E     | 0.0         | Needs Improvement |

## Running

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Tests

```bash
python manage.py test attendance exams
```

## Deployment

A `Dockerfile` and `docker-compose.yml` are included; the compose file mounts
a named volume for the SQLite database and exposes port 8000.

## License

MIT — see [LICENSE](LICENSE).
