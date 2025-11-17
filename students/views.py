from django.shortcuts import render

def dashboard(request):
    return render(request, "dashboard.html")

def students_list(request):
    return render(request, "students/students_list.html")

def reports_view(request):
    return render(request, "reports.html")

def api_external_view(request):
    return render(request, "api_external.html")