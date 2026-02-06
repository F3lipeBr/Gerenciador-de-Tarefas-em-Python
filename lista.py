class Lista:
    def __init__(self, nome):
        self.nome = nome
        self.tarefas = []

    def adicionar_tarefa(self, descricao):
        self.tarefas.append({
            "descricao": descricao,
            "concluida": False
        })

    def listar_tarefas(self):
        if not self.tarefas:
            print('Nenhuma tarefa cadastrada!')
            return

        for i, tarefa in enumerate(self.tarefas, start=1):
            status = 'Concluída' if tarefa["concluida"] else "Pendente"
            print(f"{i} - {tarefa['descricao']} [{status}]")

    def marcar_concluido(self, indice):
        if self.tarefas[indice]["concluida"]:
            return False  # já está concluída
        self.tarefas[indice]["concluida"] = True
        return True

    def marcar_pendente(self, indice):
        if not self.tarefas[indice]["concluida"]:
            return False  # já está pendente
        self.tarefas[indice]["concluida"] = False
        return True

    def editar_tarefa(self, indice, nova_descricao):
        self.tarefas[indice]["descricao"] = nova_descricao

    def apagar_tarefa(self, indice):
        self.tarefas.pop(indice)

    def salvar_conteudo(self):
        with open(f'{self.nome}.txt', 'w', encoding='utf-8') as arquivo:
            for tarefa in self.tarefas:
                arquivo.write(f"{tarefa['descricao']}|{tarefa['concluida']}\n")