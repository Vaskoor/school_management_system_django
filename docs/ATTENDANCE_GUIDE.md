# Attendance Operations Guide

## Daily flow

1. Homeroom teacher opens the classroom session for the day (one per
   classroom per date).
2. Mark each student P / A / L / E; remarks are optional.
3. The admin list shows live present/absent counts per session.

## Registers

The monthly register view prints a date-wise table with present, absent and
total per day. Saturdays are non-working days in Nepal and appear empty.

## Seeding demos

`python manage.py seed_demo --classroom 5 --month 5` fills one month
respecting Saturday holidays, then one exam and a notice.
