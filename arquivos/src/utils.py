"""Funções utilitárias do TechFlow Core."""
import re

PRIORIDADES_VALIDAS = ("baixa", "media", "alta")
STATUS_VALIDOS = ("aberta", "em andamento", "concluida")


def validar_texto(texto):
    """Retorna texto normalizado se não estiver vazio; caso contrário None."""
    if not isinstance(texto, str):
        return None
    texto = texto.strip()
    return texto if texto else None


def validar_prioridade(prioridade):
    """Normaliza e valida uma prioridade."""
    if not isinstance(prioridade, str):
        return None
    prioridade = prioridade.strip().lower()
    return prioridade if prioridade in PRIORIDADES_VALIDAS else None


def formatar_cep(cep):
    """Remove caracteres não numéricos e retorna CEP de oito dígitos ou None."""
    numeros = re.sub(r"\D", "", str(cep))
    return numeros if len(numeros) == 8 else None


def validar_valor(valor):
    """Converte valor monetário (aceita vírgula) e exige número positivo."""
    try:
        if isinstance(valor, str):
            valor = valor.strip().replace(".", "").replace(",", ".") if valor.count(",") == 1 else valor.strip()
        numero = float(valor)
        if numero <= 0:
            return None
        return round(numero, 2)
    except (TypeError, ValueError):
        return None


def entrada_segura(mensagem):
    """Lê entrada e retorna None se a operação for interrompida."""
    try:
        return input(mensagem).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nEntrada cancelada.")
        return None


def limpar_tela():
    """Exibe separador visual compatível com qualquer terminal."""
    print("\n" + "=" * 64)


def exibir_cabecalho(titulo):
    """Exibe título de seção."""
    limpar_tela()
    print(titulo.upper())
    print("=" * 64)
