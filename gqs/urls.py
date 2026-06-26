"""
URL configuration for gqs project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from tarefah import views

urlpatterns = [
        path('admin/', admin.site.urls),
        path("tarefah/", views.listar_tarefah, name="listar_tarefah"),
        path("tarefah/nova/", views.criar_tarefa, name="criar_tarefa"),
        path("tarefah/concluir/<int:tarefa_id>/", views.concluir_tarefa, name="concluir_tarefa"),
        
        path("livros/", views.listar_livros, name="listar_livros"),
        path("livros/novo/", views.criar_livro, name="criar_livro"),
        path("livros/emprestar/<int:livro_id>/", views.emprestar_livro, name="emprestar_livro"),
        path("autor/", views.listar_autores, name="listar_autores"),
        path("autor/novo/", views.criar_autor, name="criar_autor"),
]
