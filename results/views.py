from django.http import HttpResponse


def results_home(request):
    return HttpResponse("<h2>Poll Results</h2>")