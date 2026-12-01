import os

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from compartilhado.domain.erros import ErroDeDominio
from contas.domain.cadastro import normalizar_email
from contas.gestor_inicial import criar_gestor
from contas.infrastructure.models import Usuario

VARIAVEIS = {
    "nome": "GESTOR_INICIAL_NOME",
    "matricula": "GESTOR_INICIAL_MATRICULA",
    "email": "GESTOR_INICIAL_EMAIL",
    "senha": "GESTOR_INICIAL_SENHA",
}


class Command(BaseCommand):
    help = (
        "Cria o primeiro Gestor a partir das variáveis GESTOR_INICIAL_* (deploy sem "
        "terminal). Idempotente: sem as variáveis, ou com o e-mail já cadastrado, "
        "não muda nada."
    )

    def handle(self, *args, **opcoes):
        valores = {campo: os.environ.get(nome, "") for campo, nome in VARIAVEIS.items()}
        if not any(valor.strip() for valor in valores.values()):
            self.stdout.write("Gestor inicial: variáveis não definidas, nada a fazer.")
            return
        faltando = [VARIAVEIS[c] for c, v in valores.items() if not v.strip()]
        if faltando:
            raise CommandError(
                "Gestor inicial: defina também " + ", ".join(faltando) + "."
            )
        if Usuario.objects.filter(
            email__iexact=normalizar_email(valores["email"])
        ).exists():
            self.stdout.write("Gestor inicial: e-mail já cadastrado, nada mudou.")
            return
        try:
            with transaction.atomic():
                criar_gestor(**valores)
        except ErroDeDominio as erro:
            raise CommandError(f"Gestor inicial inválido: {erro.mensagem}") from erro
        self.stdout.write(self.style.SUCCESS("Gestor inicial criado."))
