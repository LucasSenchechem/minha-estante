import pytest

from estante import database


@pytest.fixture(autouse=True)
def banco_de_testes(tmp_path, monkeypatch):
    """Antes de cada teste, troca o caminho por um arq temp e cria a tabela."""
    caminho = tmp_path / "teste.db"
    monkeypatch.setattr(database, "CAMINHO_BANCO", str(caminho))
    database.criar_tabelas()