from django.http import HttpResponse


def notifications_home(request):
    return HttpResponse("<h2>Notifications</h2>")