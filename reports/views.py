from django.http import HttpResponse


def reports_home(request):
    return HttpResponse("<h2>Reports</h2>")