from django.shortcuts import render

from .models import Notice


def notice_board(request):
    notices = [n for n in Notice.objects.all() if n.is_live][:20]
    return render(request, "notices/board.html", {"notices": notices})
