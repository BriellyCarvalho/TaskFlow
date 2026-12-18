import pytest

from unittest.mock import patch, MagicMock
from src.app import app


@pytest.fixture
def cliente():
    app.config["TESTING"] = True

    with app.test_client() as cliente:
        yield cliente


def test_pagina_inicial(cliente):
    resposta = cliente.get("/")

    assert resposta.status_code == 200
    assert b"Bem-vindo ao TaskFlow!" in resposta.data


def test_pagina_cadastro(cliente):
    resposta = cliente.get("/tarefas/cadastrar")

    assert resposta.status_code == 200
    assert b"Cadastrar nova tarefa" in resposta.data


def test_pagina_listagem(cliente):
    with patch("src.routes.tarefas.conectar") as mock_conectar:
        conexao = MagicMock()
        cursor = MagicMock()

        mock_conectar.return_value = conexao
        conexao.cursor.return_value.__enter__.return_value = cursor
        cursor.fetchall.return_value = []

        resposta = cliente.get("/tarefas")

        assert resposta.status_code == 200
        assert b"Tarefas cadastradas" in resposta.data


def test_cadastrar_tarefa(cliente):
    with patch("src.routes.tarefas.conectar") as mock_conectar:
        conexao = MagicMock()
        cursor = MagicMock()

        mock_conectar.return_value = conexao
        conexao.cursor.return_value.__enter__.return_value = cursor

        resposta = cliente.post(
            "/tarefas/cadastrar",
            data={
                "titulo": "Conferir estoque",
                "descricao": "Verificar produtos disponíveis",
                "status": "A Fazer"
            }
        )

        assert resposta.status_code == 302
        cursor.execute.assert_called_once()
        conexao.commit.assert_called_once()
        conexao.close.assert_called_once()


def test_editar_tarefa(cliente):
    with patch("src.routes.tarefas.conectar") as mock_conectar:
        conexao = MagicMock()
        cursor = MagicMock()

        mock_conectar.return_value = conexao
        conexao.cursor.return_value.__enter__.return_value = cursor

        resposta = cliente.post(
            "/tarefas/editar/1",
            data={
                "titulo": "Estoque atualizado",
                "descricao": "Conferência final",
                "status": "Em Andamento"
            }
        )

        assert resposta.status_code == 302
        cursor.execute.assert_called_once()
        conexao.commit.assert_called_once()
        conexao.close.assert_called_once()


def test_excluir_tarefa(cliente):
    with patch("src.routes.tarefas.conectar") as mock_conectar:
        conexao = MagicMock()
        cursor = MagicMock()

        mock_conectar.return_value = conexao
        conexao.cursor.return_value.__enter__.return_value = cursor

        resposta = cliente.post("/tarefas/excluir/1")

        assert resposta.status_code == 302
        cursor.execute.assert_called_once()
        conexao.commit.assert_called_once()
        conexao.close.assert_called_once()
