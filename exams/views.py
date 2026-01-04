from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render

from .models import Exam


@staff_member_required
def exam_list(request):
    exams = Exam.objects.all()
    return render(request, "exams/exam_list.html", {"exams": exams})
