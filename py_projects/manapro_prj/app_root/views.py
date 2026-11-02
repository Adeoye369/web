from django.http import HttpRequest, HttpResponse

def home(req: HttpRequest)-> HttpResponse :
    return HttpResponse("<h2>Welcome to MaNAPRO <h2>")