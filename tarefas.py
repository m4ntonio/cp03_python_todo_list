import datetime
from persistencia import salvar_tarefas

STATUS_VALIDOS = ['pendente', 'em andamento', 'concluída']

def gerar_id(tarefas):
    """Gera um ID incremental consistente."""
    return max([t['id'] for t in tarefas], default=0) + 1

def cadastrar_tarefa(tarefas, descricao, data_venc, status):
    """Cadastra nova tarefa após validações básicas."""
    try:
        datetime.datetime.strptime(data_venc, '%Y-%m-%d')
    except ValueError:
        return False, "Data inválida! Use o formato YYYY-MM-DD."

    if status not in STATUS_VALIDOS:
        return False, f"Status inválido! Use um dos seguintes: {', '.join(STATUS_VALIDOS)}"

    tarefa = {
        'id': gerar_id(tarefas),
        'descricao': descricao.strip(),
        'data_venc': data_venc,
        'status': status
    }
    tarefas.append(tarefa)
    salvar_tarefas(tarefas)
    return True, f"Tarefa '{descricao}' cadastrada com sucesso!"

def listar_tarefas(tarefas, filtro_status=None, filtro_data=None):
    """Retorna lista filtrada de tarefas sem imprimir diretamente."""
    tarefas_filtradas = []
    for tarefa in tarefas:
        if (filtro_status is None or tarefa['status'] == filtro_status) and \
           (filtro_data is None or tarefa['data_venc'] == filtro_data):
            tarefas_filtradas.append(tarefa)
    return tarefas_filtradas

def atualizar_tarefa(tarefas, id_tarefa, campo, novo_valor):
    """Atualiza um campo específico de uma tarefa."""
    for tarefa in tarefas:
        if tarefa['id'] == id_tarefa:
            if campo == 'data_venc':
                try:
                    datetime.datetime.strptime(novo_valor, '%Y-%m-%d')
                except ValueError:
                    return False, "Data inválida! Use o formato YYYY-MM-DD."
            if campo == 'status' and novo_valor not in STATUS_VALIDOS:
                return False, f"Status inválido! Use um dos seguintes: {', '.join(STATUS_VALIDOS)}"

            tarefa[campo] = novo_valor
            salvar_tarefas(tarefas)
            return True, f"Tarefa ID {id_tarefa} atualizada com sucesso!"
    return False, "Tarefa não encontrada."

def remover_tarefa(tarefas, id_tarefa):
    """Remove uma tarefa pelo ID."""
    nova_lista = [t for t in tarefas if t['id'] != id_tarefa]
    if len(nova_lista) == len(tarefas):
        return False, "Tarefa não encontrada."
    salvar_tarefas(nova_lista)
    tarefas[:] = nova_lista
    return True, f"Tarefa ID {id_tarefa} removida com sucesso!"
