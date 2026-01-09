from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render

from .models import month_matrix


@staff_member_required
def monthly_register(request, year, month):
    rows = month_matrix(int(year), int(month))
    return render(request, "attendance/monthly_register.html", {
        "rows": rows, "year": year, "month": month,
    })
