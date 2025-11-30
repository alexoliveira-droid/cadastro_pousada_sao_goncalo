# Cadastro de Hospede Pousada São Gonçalo
""" Variavel Global de Armazenamento
    hospedes é uma lista vazia que guarda todos os registros de hóspedes.
    Cada hóspede é representado por um dicionário (dict) com chaves como "nome", "cpf", etc.
    Observação: dados só existem enquanto o programa roda. Para persistência precisa salvar em arquivo/BD."""

hospedes = []

""" Função Menu Mostra no terminal as opções disponíveis para o usuário.
    Não retorna valor — só imprime. Chamado dentro do loop principal."""

def mostrar_menu():
    print("\n===== SISTEMA DE CADASTRO DE HÓSPEDES =====")
    print("1. Cadastrar hóspede")
    print("2. Listar hóspedes")
    print("3. Alterar dados de um hóspede")
    print("4. Excluir hóspede")
    print("5. Sair")

""" Função utilitária para exibir labels: 
    Recebe uma string (nome da chave do dicionário) e converte em um rótulo mais legível:
    Substitui _ por espaço e aplica title() (primeira letra maiúscula de cada palavra).
    Ex.: "data_nascimento" → "Data Nascimento".
    Útil ao pedir para alterar campos (mostra o nome com formato humano)."""

def label_para_exibir(chave: str) -> str:
# Transforma nomes de campos como 'data_nascimento' em 'Data Nascimento'
    return chave.replace('_', ' ').title()

""" cadastrar hospede: Faz várias chamadas a input() para coletar os dados do hóspede; strip() remove espaços sobressalentes.
    Cria um dict com todas as informações e adiciona (append) esse dict em hospedes.
    Mensagem de confirmação ao final.
    Observações:
    Não há validação (formato de CPF, CEP, datas, campos obrigatórios).
    Campos vazios são permitidos (se usuário só apertar Enter). """

def cadastrar_hospede():
    print("\n=== Dados do Hóspede ===")
    nome_hospede = input("Hóspede: ").strip()
    nacionalidade = input("Nacionalidade: ").strip()
    data_de_nascimento = input("Data de Nascimento: ").strip()
    documento_de_identidade = input("RG: ").strip()
    cpf = input("CPF: ").strip()
    passaporte = input("Passaporte: ").strip()
    endereco = input("Endereço: ").strip()
    bairro = input("Bairro: ").strip()
    cidade = input("Cidade: ").strip()
    uf = input("UF: ").strip()
    cep = input("CEP: ").strip()
    telefone = input("Telefone: ").strip()
    email = input("E-mail: ").strip()

    hospede = {
        "nome": nome_hospede,
        "nacionalidade": nacionalidade,
        "data_nascimento": data_de_nascimento,
        "rg": documento_de_identidade,
        "cpf": cpf,
        "passaporte": passaporte,
        "endereco": endereco,
        "bairro": bairro,
        "cidade": cidade,
        "uf": uf,
        "cep": cep,
        "telefone": telefone,
        "email": email
    }

    hospedes.append(hospede)
    print(f"\nHóspede '{nome_hospede}' cadastrado com sucesso!")

""" lista hóspedes: Se hospedes estiver vazio, informa e retorna.
    Usa enumerate(..., start=1) para numerar cada hóspede (útil para selecionar índice nas operações de alterar/excluir).
    Usa h.get('campo','') para evitar KeyError caso a chave não exista.
    Imprime um resumo legível por hóspede (nome, CPF, endereço, contatos)."""

def listar_hospedes():
    if not hospedes:
        print("\nNenhum hóspede cadastrado.")
        return

    print("\n=== Lista de Hóspedes ===")
    for i, h in enumerate(hospedes, start=1):
        print(f"\n[{i}] {h.get('nome','')} - {h.get('cpf','')}")
        print(f"  Nacionalidade: {h.get('nacionalidade','')}")
        print(f"  Nascimento: {h.get('data_nascimento','')}")
        print(f"  RG: {h.get('rg','')} | Passaporte: {h.get('passaporte','')}")
        print(f"  Endereço: {h.get('endereco','')}, {h.get('bairro','')} - {h.get('cidade','')}/{h.get('uf','')}")
        print(f"  CEP: {h.get('cep','')} | Telefone: {h.get('telefone','')} | E-mail: {h.get('email','')}")

""" alterar hospede: Verifica lista vazia e chama listar_hospedes() para o usuário ver os índices.
    Lê número do hóspede, converte para índice (subtrai 1).
    Valida índice (dentro do intervalo).
    chaves define quais campos serão solicitados.
    Para cada chave, mostra o valor atual e permite que o usuário digite um novo valor:
    Se o usuário deixar em branco, mantém o valor antigo.
    Se digitar algo, atualiza o dicionário.
    Usa try/except ValueError para capturar entrada não numérica.
    Observações:
    Não há confirmação antes de salvar.
    Não há validações (p.ex. não permite duplicar CPF sem aviso)."""

def alterar_hospede():
    if not hospedes:
        print("\nNenhum hóspede cadastrado para alterar.")
        return

    listar_hospedes()

    try:
        indice = int(input("\nDigite o número do hóspede que deseja alterar: ")) - 1
        if indice < 0 or indice >= len(hospedes):
            print("Número inválido.")
            return

        hospede = hospedes[indice]
        print("\nDigite os novos dados (deixe em branco para manter o atual):")

        chaves = [
            'nome', 'nacionalidade', 'data_nascimento', 'rg', 'cpf',
            'passaporte', 'endereco', 'bairro', 'cidade', 'uf', 'cep',
            'telefone', 'email'
        ]

        for chave in chaves:
            atual = hospede.get(chave,'')
            novo_valor = input(f"{label_para_exibir(chave)} ({atual}): ").strip()
            if novo_valor:
                hospede[chave] = novo_valor

        print("\nDados do hóspede atualizados com sucesso!")
    except ValueError:
        print("Digite um número válido.")

""" excluir hospede: Semelhante ao alterar: lista hóspedes, pede índice, valida e usa pop para remover pelo índice.
    pop retorna o dicionário removido, usado para informar o nome.
    try/except para captura de entradas inválidas. """

def excluir_hospede():
    if not hospedes:
        print("\nNenhum hóspede cadastrado para excluir.")
        return

    listar_hospedes()

    try:
        indice = int(input("\nDigite o número do hóspede que deseja excluir: ")) - 1
        if 0 <= indice < len(hospedes):
            removido = hospedes.pop(indice)
            print(f"\nHóspede '{removido.get('nome','')}' removido com sucesso!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")

""" loop principal (fluxo do Programa)
    Enquanto True, mostra o menu e lê a opção do usuário.
    Usa if/elif para chamar a função apropriada.
    Se opção 5, imprime mensagem e break para encerrar o loop (terminar o programa).
    Caso contrário, informa que a opção é inválida."""

while True:
    mostrar_menu()
    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cadastrar_hospede()
    elif opcao == "2":
        listar_hospedes()
    elif opcao == "3":
        alterar_hospede()
    elif opcao == "4":
        excluir_hospede()
    elif opcao == "5":
        print("\nEncerrando o sistema... até logo!")
        break
    else:
        print("Opção inválida, tente novamente.")
