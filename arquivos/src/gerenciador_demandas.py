"""CRUD de demandas do TechFlow Core (armazenamento em memória)."""
from .utils import validar_texto, validar_prioridade, validar_valor, STATUS_VALIDOS
from .integracoes_api import consultar_cep, consultar_cotacao_dolar, converter_brl_para_usd

DEMANDAS = []
PROXIMO_ID = 1


def cadastrar_demanda(titulo, solicitante, prioridade, cep, valor_estimado_brl):
    """Valida e cria demanda; retorna registro ou None."""
    global PROXIMO_ID
    titulo = validar_texto(titulo)
    solicitante = validar_texto(solicitante)
    prioridade = validar_prioridade(prioridade)
    cep = validar_texto(cep)
    valor = validar_valor(valor_estimado_brl)
    if not all((titulo, solicitante, prioridade, cep, valor)):
        return None
    endereco, erro = consultar_cep(cep)
    cidade = endereco["cidade"] if endereco else "Não consultada"
    cep_formatado = endereco["cep"] if endereco else cep
    demanda = {
        "id": PROXIMO_ID,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep_formatado,
        "cidade": cidade,
        "status": "aberta",
        "valor_estimado_brl": valor,
    }
    DEMANDAS.append(demanda)
    PROXIMO_ID += 1
    return demanda


def listar_demandas():
    """Retorna cópia da lista de demandas."""
    return list(DEMANDAS)


def buscar_demanda(id_demanda):
    """Busca pelo ID ou retorna None."""
    try:
        identificador = int(id_demanda)
    except (TypeError, ValueError):
        return None
    return next((d for d in DEMANDAS if d["id"] == identificador), None)


def filtrar_demandas(prioridade):
    """Filtra por prioridade válida."""
    prioridade = validar_prioridade(prioridade)
    if not prioridade:
        return []
    return [d for d in DEMANDAS if d["prioridade"] == prioridade]


def atualizar_status(id_demanda, novo_status):
    """Atualiza status para valor permitido; retorna True se alterou."""
    demanda = buscar_demanda(id_demanda)
    if not demanda or not isinstance(novo_status, str):
        return False
    status = novo_status.strip().lower()
    if status not in STATUS_VALIDOS:
        return False
    demanda["status"] = status
    return True


def excluir_demanda(id_demanda):
    """Exclui registro pelo ID e retorna True se encontrou."""
    demanda = buscar_demanda(id_demanda)
    if not demanda:
        return False
    DEMANDAS.remove(demanda)
    return True


def obter_cotacao():
    """Retorna cotação de dólar (valor, erro)."""
    dados, erro = consultar_cotacao_dolar()
    return (dados["valor"], None) if dados else (None, erro)


def exibir_demandas(demandas=None):
    """Exibe demandas e conversão estimada para USD se a API responder."""
    demandas = DEMANDAS if demandas is None else demandas
    if not demandas:
        print("Nenhuma demanda cadastrada.")
        return
    cotacao, erro = obter_cotacao()
    if cotacao:
        print(f"Cotação USD/BRL: R$ {cotacao:.4f}")
    else:
        print(f"Cotação indisponível ({erro}); valores em reais serão exibidos.")
    for d in demandas:
        valor = d.get("valor_estimado_brl", 0)
        usd = converter_brl_para_usd(valor, cotacao) if cotacao else None
        print("-" * 60)
        print(f"ID {d['id']} | {d['titulo']} | {d['status']}")
        print(f"Solicitante: {d['solicitante']} | Prioridade: {d['prioridade']}")
        print(f"CEP/Cidade: {d['cep']} / {d['cidade']}")
        print(f"Estimativa: R$ {valor:.2f}" + (f" | US$ {usd:.2f}" if usd is not None else " | Conversão indisponível"))
