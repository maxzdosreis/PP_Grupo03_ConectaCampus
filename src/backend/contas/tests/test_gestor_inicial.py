"""Comando garantir_gestor_inicial (INF-10): primeiro Gestor num deploy sem terminal."""

from io import StringIO

import pytest
from django.core.management import CommandError, call_command

from contas.domain.perfil import PerfilUsuario
from contas.infrastructure.models import Usuario

pytestmark = pytest.mark.django_db

SENHA = "gestora-de-teste-forte-123"
VARIAVEIS = {
    "GESTOR_INICIAL_NOME": "Gestora de Teste",
    "GESTOR_INICIAL_MATRICULA": "9000001",
    "GESTOR_INICIAL_EMAIL": "gestora.inicial@exemplo.com",
    "GESTOR_INICIAL_SENHA": SENHA,
}


@pytest.fixture(autouse=True)
def _sem_variaveis(monkeypatch, settings):
    settings.PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]
    for nome in VARIAVEIS:
        monkeypatch.delenv(nome, raising=False)


def _definir(monkeypatch, **trocas):
    for nome, valor in {**VARIAVEIS, **trocas}.items():
        monkeypatch.setenv(nome, valor)


def _executar():
    saida = StringIO()
    call_command("garantir_gestor_inicial", stdout=saida)
    return saida.getvalue()


def test_sem_variaveis_nao_faz_nada():
    assert "nada a fazer" in _executar()
    assert not Usuario.objects.exists()


def test_variaveis_so_com_espacos_contam_como_ausentes(monkeypatch):
    _definir(monkeypatch, **{nome: "  " for nome in VARIAVEIS})
    assert "nada a fazer" in _executar()
    assert not Usuario.objects.exists()


def test_variaveis_incompletas_citam_as_que_faltam(monkeypatch):
    monkeypatch.setenv("GESTOR_INICIAL_EMAIL", VARIAVEIS["GESTOR_INICIAL_EMAIL"])
    with pytest.raises(CommandError) as erro:
        _executar()
    assert str(erro.value) == (
        "Gestor inicial: defina também GESTOR_INICIAL_NOME, "
        "GESTOR_INICIAL_MATRICULA, GESTOR_INICIAL_SENHA."
    )
    assert not Usuario.objects.exists()


def test_cria_um_gestor_com_acesso_ao_admin_e_senha_com_hash(monkeypatch):
    _definir(monkeypatch, GESTOR_INICIAL_EMAIL="  Gestora.Inicial@Exemplo.com ")
    saida = _executar()

    assert "Gestor inicial criado." in saida
    assert SENHA not in saida
    gestor = Usuario.objects.get()
    assert gestor.email == "gestora.inicial@exemplo.com"
    assert gestor.nome == "Gestora de Teste"
    assert gestor.matricula == "9000001"
    assert gestor.perfil == PerfilUsuario.GESTOR
    assert gestor.is_staff
    assert gestor.is_superuser
    assert gestor.password != SENHA
    assert gestor.check_password(SENHA)


def test_segunda_execucao_nao_muda_nada(monkeypatch):
    _definir(monkeypatch)
    _executar()
    senha_gravada = Usuario.objects.get().password

    _definir(monkeypatch, GESTOR_INICIAL_SENHA="outra-senha-bem-diferente-456")
    saida = _executar()

    assert "já cadastrado" in saida
    assert Usuario.objects.count() == 1
    assert Usuario.objects.get().password == senha_gravada


def test_email_ja_cadastrado_sem_diferenciar_caixa_nao_promove_ninguem(monkeypatch):
    Usuario.objects.create_user(
        "gestora.inicial@exemplo.com", SENHA, nome="Outra Pessoa", matricula="123"
    )
    _definir(monkeypatch, GESTOR_INICIAL_EMAIL="GESTORA.INICIAL@exemplo.com")

    assert "já cadastrado" in _executar()
    assert Usuario.objects.get().perfil == PerfilUsuario.SOLICITANTE


def test_senha_fraca_e_recusada_sem_criar_nada(monkeypatch):
    _definir(monkeypatch, GESTOR_INICIAL_SENHA="12345678")
    with pytest.raises(CommandError, match=r"^Gestor inicial inválido: ") as erro:
        _executar()
    assert "12345678" not in str(erro.value)
    assert not Usuario.objects.exists()


def test_matricula_invalida_usa_a_mensagem_do_dominio(monkeypatch):
    _definir(monkeypatch, GESTOR_INICIAL_MATRICULA="ABC-1")
    with pytest.raises(CommandError) as erro:
        _executar()
    assert str(erro.value) == (
        "Gestor inicial inválido: A matrícula deve ter só dígitos (0 a 9), "
        "sem letras, espaços nem símbolos."
    )
    assert not Usuario.objects.exists()
