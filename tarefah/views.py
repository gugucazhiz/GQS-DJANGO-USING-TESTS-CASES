from django.shortcuts import render, redirect, get_object_or_404
from tarefah.models import Tarefa,Autor, Livro


def listar_tarefah(request):
    tarefah = Tarefa.objects.order_by("-criada_em")
    return render(request, "tarefah/listar.html", {"tarefah": tarefah})

def criar_tarefa(request):
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        descricao = request.POST.get("descricao")

        if titulo:
            Tarefa.objects.create(
                titulo=titulo, 
                descricao=descricao
            )
            return redirect("listar_tarefah")
    return render(request, "tarefah/formulario.html")

def concluir_tarefa(request, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id=tarefa_id)
    tarefa.concluida = True
    tarefa.save()
    return redirect("listar_tarefah")


################# LIVROS


def listar_livros(request):
    livros = Livro.objects.select_related("autor").all()
    return render(request, "biblioteca/livros.html", {"livros": livros})

def listar_autores(request):
    autor = Autor.objects.all()
    return render(request, "biblioteca/autor.html", {"autor": autor})


def criar_autor(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        nacionalidade = request.POST.get("nacionalidade")

        if nome:
            Autor.objects.create(
                nome=nome,
                nacionalidade=nacionalidade
            )
            return redirect("listar_livros")

    return render(request, "biblioteca/autor_form.html")


def criar_livro(request):
    autores = Autor.objects.all()
    if request.method == "POST":
        titulo = request.POST.get("titulo")
        ano = request.POST.get("ano")
        autor_id = request.POST.get("autor")

        if titulo and autor_id:
            Livro.objects.create(
                titulo=titulo,
                ano=ano,
                autor_id=autor_id,
                disponivel=True
            )
            return redirect("listar_livros")

    return render(request, "biblioteca/livro_form.html", {"autores": autores})


def emprestar_livro(request, livro_id):
    livro = get_object_or_404(Livro, id=livro_id)

    if livro.disponivel:
        livro.disponivel = False
        livro.save()

    return redirect("listar_livros")
