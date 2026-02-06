from lista import Lista

lista_atual = None

#função para o menu 
def menu():
    print('\n1 - Criar lista')
    print('2 - Criar tarefa')
    print('3 - Marcar tafefa como concluida')
    print('4 - Marcar tafefa como pendente')
    print('5 - Listar tarefas')
    print('6 - Editar lista')
    print('7 - Excluir lista ')
    print('8 - Salvar conteudo da lista')
    print('9 - Sair do programa ')

while True:
    menu()

#força o usuário a escrever um número para navegar no menu
    try:
        escolha = int(input('\nEscolha o que deseja fazer: '))

#se o usuário escrever qualquer coisa que não seja um número, ele retorna o print de erro
    except ValueError:
        print('\nErro! Você precisa digitar um número.')
        continue

#Criação da lista 
    if escolha == 1:

        nome = input('\nNome da lista: ')
        lista_atual = Lista(nome)
        print(f"\nLista: {nome}, foi criada com sucesso!")

#Criar uma tarefa

    elif escolha == 2:

        if lista_atual is None:
            print('\nCrie uma lista primeiro!')
            continue

        descricao = input('Digite a descrição da tarefa: ')
        lista_atual.adicionar_tarefa(descricao)

        print('Tarefa adicionada com sucesso!')

#Marcar alguma tarefa como concluida
    elif escolha == 3:

        if lista_atual is None:
            print('\nCrie uma lista primeiro!')
            continue

        try:

            lista_atual.listar_tarefas()
            opcao = int(input('\nDigite o número da tarefa concluída: '))
            sucesso = lista_atual.marcar_concluido(opcao - 1)

            if sucesso:
                print('\nTarefa marcada como concluída!')
            else:
                print('\nEssa tarefa já está concluída!')

        except (ValueError, IndexError):
            print('\nEscolha inválida!')

#marcar alguma tarefa como pendente
    elif escolha ==4:

        if lista_atual is None:
            print('\nCrie uma lista primeiro!')
            continue
        
        try:

            lista_atual.listar_tarefas()
            opcao = int(input('\nDigite o número da tarefa que deseja marcar como pendente: '))
            sucesso = lista_atual.marcar_pendente(opcao - 1)

            if sucesso:
                print('\nTarefa marcada como pendente')

            else:
                print('\nTarefa já está como pendente')
            
        except (ValueError, IndexError):
            print('\nEscolha inválida')

#Listar tarefas
    elif escolha ==5:

        if lista_atual is None:
            print('\nCrie uma lista primeiro!')
            
        else:
            lista_atual.listar_tarefas()

#Editar a lista
    elif escolha ==6:

        if lista_atual is None:
            print('\nCrie uma lista primeiro!')
            continue

        if not lista_atual.tarefas:
            print('\nNenhuma tarefa para editar!')
            continue
        
        lista_atual.listar_tarefas()

        try:
            numero = int(input('Qual tarefa deseja escolher?: '))
            nova_descricao = input('Digite a nova descrição: ')

            lista_atual.editar_tarefa(numero - 1, nova_descricao)

            print('\nTarefa editada com sucesso!')

        except (ValueError, IndexError):
            print('\nEscolha inválida!')

#Excluir a lista
    elif escolha ==7:

        if lista_atual is None:
            print('\nCrie uma lista primeiro!')
            continue

        print('\n1 - Sim')
        print('2 - Não')

        try:

            confirmacao = int(input('\nDeseja realmente excluir a lista?: '))
        
            if confirmacao == 1:
                lista_atual = None
                print('\nLista excluída com sucesso!')
        
            elif confirmacao == 2:
                print('\nOperação cancelada.')

            else:
                print('\nErro! Número inválido')
        
        except(IndexError, ValueError):
            print('\nEscolha inválida! Precisa ser um número')

#Salvar o conteudo da lista em arquivo txt
    elif escolha ==8:

        if lista_atual is None:
            print('\nCrie uma lista primeiro!')

        else:
            lista_atual.salvar_conteudo()
            print('\nConteúdo salvo com Sucesso!')

#opcao para sair do programa
    elif escolha ==9:
        print('\nEncerrando programa...')
        break

#se for digitado um número errado, ele retorna esse print
# e faz o usuário escolher de novo
    else:
        print('\nErro! Digite um número válido')