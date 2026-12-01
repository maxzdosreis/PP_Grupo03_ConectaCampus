"""Criação de um Gestor fora do cadastro público (INF-10).

Fica na raiz do app, fora das camadas, como composição: usa as regras do domínio
(DadosDeCadastro), a política de senha e o manager do Usuario. Quem chama: o comando
garantir_gestor_inicial (deploy em nuvem, sem terminal) e os dados de exemplo.
"""

from contas.domain.cadastro import DadosDeCadastro
from contas.infrastructure.models import Usuario
from contas.infrastructure.politica_de_senha import PoliticaDeSenhaDjango


def criar_gestor(*, nome: str, matricula: str, email: str, senha: str) -> Usuario:
    dados = DadosDeCadastro(nome=nome, matricula=matricula, email=email)
    PoliticaDeSenhaDjango().validar(senha, dados)
    return Usuario.objects.create_superuser(
        dados.email, senha, nome=dados.nome, matricula=dados.matricula
    )
