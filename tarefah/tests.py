from django.test import TestCase
from django.urls import reverse

from .models import Tarefa,Autor,Livro


# class TestesTarefah(TestCase):
#     def setUp(self):
#         self.tarefa = Tarefa.objects.create(
#             titulo="Estudar Django",
#             descricao="Revisar testes de integração",
#             concluida=False,
#         )
    
#     def test_cadastrar_tarefah(self):
#         dados = {
#             "titulo": "Ler documentação",
#             "descricao": "Entender o fluxo completo",
#         }
#         response = self.client.post(reverse("criar_tarefa"), dados)
#         self.assertEqual(response.status_code, 302)
#         self.assertEqual(Tarefa.objects.count(), 2)
#         nova_tarefah = Tarefa.objects.last()
#         self.assertEqual(nova_tarefah.titulo, "Ler documentação")
#         self.assertEqual(nova_tarefah.descricao, "Entender o fluxo completo")
#         self.assertFalse(nova_tarefah.concluida)
#         self.assertRedirects(response, reverse("listar_tarefah"))

# class TarefahTests(TestCase):
#     def setUp(self):
#         self.tarefa = Tarefa.objects.create(
#             titulo="Estudar Django",
#             descricao="Revisar testes de integração",
#             concluida=False,
#         )

#     def test_criacao(self):
#         self.assertEqual(self.tarefa.titulo, "Estudar Django")
#         self.assertEqual(self.tarefa.descricao, "Revisar testes de integração")
#         self.assertFalse(self.tarefa.concluida)

#     def test_lista_mostra_tarefah_salvas_no_banco(self):
#         response = self.client.get(reverse("listar_tarefah"))
#         self.assertEqual(response.status_code, 200)
#         self.assertContains(response, "Estudar Django")
#         self.assertContains(response, "Revisar testes de integração")
#         self.assertTemplateUsed(response, "tarefah/listar.html")


# class TestesConcluirTarefah(TestCase):

#     def setUp(self):
#         self.tarefa = Tarefa.objects.create(
#             titulo="Estudar Django",
#             descricao="Revisar testes de integração",
#             concluida=False,
#         )

#     def test_concluir_tarefa(self):
#         response = self.client.get(reverse("concluir_tarefa", args=[self.tarefa.id]))
#         self.assertEqual(response.status_code, 302)
#         self.tarefa.refresh_from_db()
#         self.assertTrue(self.tarefa.concluida)
#         self.assertRedirects(response, reverse("listar_tarefah"))
#         self.assertEqual(Tarefa.objects.count(), 1)
#         tarefa_atualizada = Tarefa.objects.get(id=self.tarefa.id)
#         self.assertTrue(tarefa_atualizada.concluida)

# class TestesValidacaoTarefah(TestCase):
#     def test_nao_cadastra_sem_titulo(self):
#         dados_invalidos = {
#             "titulo": "",
#             "descricao": "Sem título não deve salvar",
#         }
#         response = self.client.post(reverse("criar_tarefa"), dados_invalidos)
#         self.assertEqual(response.status_code, 200)
#         self.assertEqual(Tarefa.objects.count(), 0)



# TESTES DOS LIVROS PARA PROVs

class TestListagemLivros(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome="Machado de Assis",
            nacionalidade="Brasileiro"
        )
        self.livro = Livro.objects.create(
            titulo="Dom Casmurro",
            ano=1899,
            disponivel=True,
            autor=self.autor
        )

    def test_pagina_responde_com_sucesso(self):
        response = self.client.get(reverse("listar_livros"))
        self.assertEqual(response.status_code, 200)

    def test_livros_cadastrados_aparecem_na_listagem(self):
        response = self.client.get(reverse("listar_livros"))
        self.assertContains(response, "Dom Casmurro")

    def test_informacoes_correspondem_aos_dados_salvos(self):
        response = self.client.get(reverse("listar_livros"))
        self.assertContains(response, "Dom Casmurro")
        self.assertTemplateUsed(response, "biblioteca/livros.html")
        self.assertIn(self.livro, response.context["livros"])


class TestCadastroAutor(TestCase):
    def test_autor_e_salvo_no_banco(self):
        dados = {
            "nome": "Clarice Lispector",
            "nacionalidade": "Brasileira"
        }
        self.client.post(reverse("criar_autor"), dados)
        self.assertEqual(Autor.objects.count(), 1)

    def test_resposta_da_aplicacao_apos_cadastro(self):
        dados = {
            "nome": "Clarice Lispector",
            "nacionalidade": "Brasileira"
        }
        response = self.client.post(reverse("criar_autor"), dados)
        self.assertRedirects(response, reverse("listar_livros"))

    def test_campos_obrigatorios_sao_aceitos_corretamente(self):
        dados = {
            "nome": "Jorge Amado",
            "nacionalidade": "Brasileiro"
        }
        self.client.post(reverse("criar_autor"), dados)
        autor = Autor.objects.get(nome="Jorge Amado")
        self.assertEqual(autor.nome, "Jorge Amado")
        self.assertEqual(autor.nacionalidade, "Brasileiro")


class TestCadastroLivro(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome="José Saramago",
            nacionalidade="Português"
        )

    def test_livro_e_salvo_corretamente(self):
        dados = {
            "titulo": "Ensaio sobre a Cegueira",
            "ano": 1995,
            "autor": self.autor.id
        }
        self.client.post(reverse("criar_livro"), dados)
        self.assertEqual(Livro.objects.count(), 1)

    def test_associacao_com_autor_e_mantida(self):
        dados = {
            "titulo": "Ensaio sobre a Cegueira",
            "ano": 1995,
            "autor": self.autor.id
        }
        self.client.post(reverse("criar_livro"), dados)
        livro = Livro.objects.get(titulo="Ensaio sobre a Cegueira")
        self.assertEqual(livro.autor, self.autor)

    def test_comportamento_esperado_apos_envio_do_formulario(self):
        dados = {
            "titulo": "Ensaio sobre a Cegueira",
            "ano": 1995,
            "autor": self.autor.id
        }
        response = self.client.post(reverse("criar_livro"), dados)
        self.assertRedirects(response, reverse("listar_livros"))


class TestEmprestimoLivro(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome="Gabriel García Márquez",
            nacionalidade="Colombiano"
        )
        self.livro = Livro.objects.create(
            titulo="Cem Anos de Solidão",
            ano=1967,
            disponivel=True,
            autor=self.autor
        )

    def test_livro_e_localizado_corretamente(self):
        response = self.client.get(
            reverse("emprestar_livro", args=[self.livro.id])
        )
        self.assertEqual(response.status_code, 302)

    def test_estado_de_disponibilidade_e_alterado(self):
        self.client.get(reverse("emprestar_livro", args=[self.livro.id]))
        self.livro.refresh_from_db()
        self.assertFalse(self.livro.disponivel)

    def test_alteracao_e_persistida_no_banco(self):
        self.client.get(reverse("emprestar_livro", args=[self.livro.id]))
        livro_atualizado = Livro.objects.get(id=self.livro.id)
        self.assertFalse(livro_atualizado.disponivel)
        self.assertRedirects(
            self.client.get(reverse("emprestar_livro", args=[self.livro.id])),
            reverse("listar_livros")
        )


class TestValidacaoCadastro(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome="Autor Existente",
            nacionalidade="Brasileiro"
        )

    def test_livro_invalido_sem_titulo_nao_e_salvo(self):
        dados_invalidos = {
            "titulo": "",
            "ano": 2020,
            "autor": self.autor.id
        }
        self.client.post(reverse("criar_livro"), dados_invalidos)
        self.assertEqual(Livro.objects.count(), 0)

    def test_autor_invalido_sem_nome_nao_e_salvo(self):
        dados_invalidos = {
            "nome": "",
            "nacionalidade": "Brasileiro"
        }
        self.client.post(reverse("criar_autor"), dados_invalidos)
        self.assertEqual(Autor.objects.count(), 1)  # apenas o do setUp

    def test_livro_invalido_sem_autor_nao_e_salvo(self):
        dados_invalidos = {
            "titulo": "Livro Sem Autor",
            "ano": 2020,
            "autor": ""
        }
        self.client.post(reverse("criar_livro"), dados_invalidos)
        self.assertEqual(Livro.objects.count(), 0)

    def test_resposta_correta_para_cadastro_invalido(self):
        dados_invalidos = {
            "titulo": "",
            "ano": 2020,
            "autor": self.autor.id
        }
        response = self.client.post(reverse("criar_livro"), dados_invalidos)
        # sem título, a view re-renderiza o formulário (200) em vez de redirecionar
        self.assertEqual(response.status_code, 200)
