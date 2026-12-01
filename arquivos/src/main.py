"""Menu principal integrado do TechFlow Core."""
from . import gerenciador_demandas as gd
from .utils import entrada_segura, validar_texto, validar_prioridade, validar_valor, exibir_cabecalho
from .integracoes_api import consultar_cep, consultar_cotacao_dolar


def pedir(mensagem):
    """Solicita entrada, retornando None se cancelada."""
    return entrada_segura(mensagem)


def menu_cadastrar():
    exibir_cabecalho("Cadastro de demanda")
    titulo = pedir("Título: ")
    solicitante = pedir("Solicitante: ")
    prioridade = pedir("Prioridade (baixa/media/alta): ")
    cep = pedir("CEP: ")
    valor = pedir("Valor estimado (R$): ")
    if None in (titulo, solicitante, prioridade, cep, valor):
        return
    registro = gd.cadastrar_demanda(titulo, solicitante, prioridade, cep, valor)
    print(f"Demanda cadastrada! ID {registro['id']}" if registro else "Dados inválidos. Revise os campos e o valor positivo.")


def menu_buscar():
    identificador = pedir("ID para buscar: ")
    if identificador is None:
        return
    demanda = gd.buscar_demanda(identificador)
    gd.exibir_demandas([demanda] if demanda else [])


def menu_atualizar():
    identificador = pedir("ID: ")
    status = pedir("Novo status (aberta/em andamento/concluida): ")
    if identificador is None or status is None:
        return
    print("Status atualizado." if gd.atualizar_status(identificador, status) else "ID ou status inválido.")


def menu_excluir():
    identificador = pedir("ID para excluir: ")
    if identificador is None:
        return
    print("Demanda excluída." if gd.excluir_demanda(identificador) else "ID não encontrado.")


def menu_filtrar():
    prioridade = pedir("Prioridade (baixa/media/alta): ")
    if prioridade is None:
        return
    filtro = gd.filtrar_demandas(prioridade)
    if not validar_prioridade(prioridade):
        print("Prioridade inválida.")
    else:
        gd.exibir_demandas(filtro)


def consultar_cep_menu():
    cep = pedir("CEP para consulta: ")
    if cep is None:
        return
    dados, erro = consultar_cep(cep)
    print(dados if dados else erro)


def consultar_dolar_menu():
    dados, erro = consultar_cotacao_dolar()
    print(f"USD/BRL: R$ {dados['valor']:.4f} ({dados.get('data_hora', '')})" if dados else erro)


def main():
    """Executa menu até a opção sair."""
    while True:
        print("\nTECHFLOW CORE — Gestão de Demandas")
        print("1. Cadastrar demanda\n2. Listar demandas\n3. Buscar por ID\n4. Atualizar status\n5. Excluir demanda\n6. Filtrar por prioridade\n7. Consultar CEP\n8. Consultar cotação USD/BRL\n0. Sair")
        opcao = pedir("Opção: ")
        if opcao is None or opcao == "0":
            print("Encerrando. Até logo!")
            break
        acoes = {"1": menu_cadastrar, "2": lambda: gd.exibir_demandas(), "3": menu_buscar,
                 "4": menu_atualizar, "5": menu_excluir, "6": menu_filtrar,
                 "7": consultar_cep_menu, "8": consultar_dolar_menu}
        acao = acoes.get(opcao)
        if acao:
            try:
                acao()
            except (KeyboardInterrupt, EOFError):
                print("\nOperação cancelada.")
            except Exception as exc:
                print(f"Ocorreu um erro inesperado, operação interrompida com segurança: {exc}")
        else:
            print("Opção inválida. Escolha uma opção do menu.")


if __name__ == "__main__":
    main()
