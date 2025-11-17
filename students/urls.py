from django.urls import path
from . import views

app_name = "students"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    # CRUD estudiantes
    path("estudiantes/", views.students_list, name="list"),
    path("estudiantes/nuevo/", views.student_create, name="create"),
    path("estudiantes/<int:pk>/", views.student_detail, name="detail"),
    path("estudiantes/<int:pk>/editar/", views.student_update, name="update"),
    path("estudiantes/<int:pk>/eliminar/", views.student_delete, name="delete"),

    # Otras vistas
    path("reportes/", views.reports_view, name="reports"),
    path("api-externa/", views.api_external_view, name="api_external"),
]