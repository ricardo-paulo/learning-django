from django.urls import path
from alunos import views

urlpatterns = [
    path("", views.index, name="index"), #redireciona pro index.html
    path("Django_API_Mobile/alunos/", views.alunos_api, name="alunos_api"),
    path("Django_API_Mobile/alunos/<int:pk>/", views.excluir_api, name="excluir_api"),
]

