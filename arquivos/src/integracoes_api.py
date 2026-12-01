"""Integrações HTTP com ViaCEP e AwesomeAPI usando bibliotecas nativas."""
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

TIMEOUT = 8
URL_VIACEP = "https://viacep.com.br/ws/{}/json/"
URL_COTACAO = "https://economia.awesomeapi.com.br/json/last/USD-BRL"


def consultar_json(url):
    """Obtém JSON de uma URL e retorna (dados, erro) sem propagar falhas comuns."""
    req = Request(url, headers={"User-Agent": "TechFlow-Core/1.0"})
    try:
        with urlopen(req, timeout=TIMEOUT) as resposta:
            return json.loads(resposta.read().decode("utf-8")), None
    except HTTPError as exc:
        return None, f"Erro HTTP {exc.code}."
    except URLError:
        return None, "Sem conexão ou serviço indisponível."
    except TimeoutError:
        return None, "A consulta demorou demais (timeout)."
    except (json.JSONDecodeError, UnicodeDecodeError):
        return None, "Resposta inválida do serviço."
    except OSError:
        return None, "Não foi possível acessar o serviço."


def consultar_cep(cep):
    """Consulta CEP e retorna dados básicos do endereço e erro opcional."""
    from .utils import formatar_cep
    cep_limpo = formatar_cep(cep)
    if not cep_limpo:
        return None, "CEP inválido: informe oito números."
    dados, erro = consultar_json(URL_VIACEP.format(cep_limpo))
    if erro:
        return None, erro
    if not isinstance(dados, dict) or dados.get("erro"):
        return None, "CEP não encontrado."
    return {
        "cep": dados.get("cep", cep_limpo),
        "logradouro": dados.get("logradouro", ""),
        "bairro": dados.get("bairro", ""),
        "cidade": dados.get("localidade", ""),
        "uf": dados.get("uf", ""),
    }, None


def consultar_cotacao_dolar():
    """Consulta USD/BRL e retorna dicionário com valor de venda (bid)."""
    dados, erro = consultar_json(URL_COTACAO)
    if erro:
        return None, erro
    try:
        item = dados["USDBRL"]
        valor = float(item["bid"])
        if valor <= 0:
            raise ValueError
        return {"moeda": "USD/BRL", "valor": valor, "data_hora": item.get("create_date", "")}, None
    except (KeyError, TypeError, ValueError):
        return None, "Não foi possível interpretar a cotação."


def converter_brl_para_usd(valor_brl, cotacao):
    """Converte reais para dólares pela cotação informada."""
    try:
        valor, cambio = float(valor_brl), float(cotacao)
        if valor < 0 or cambio <= 0:
            return None
        return round(valor / cambio, 2)
    except (TypeError, ValueError):
        return None
