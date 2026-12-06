from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from rooms.models import Room


def home(req: HttpRequest)->HttpResponse:
    room_discuss = Room.objects.all()
    context = {'room_discuss': room_discuss}
    return render(req, "app_main/home.html", context=context)