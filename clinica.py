pacientes = []
filaDeEspera = []

def inseriPacientes():
    nome = input("Digite o nome do paciente: ").strip()
    if nome == "":
        print("O nome não pode ser em branco") 
        return
    cpf = int(input("Digite o CPF do paciente: "))
    
    paciente = {
    "nome": nome,
    "cpf": cpf
    }
    
    filaDeEspera.append(paciente)
    opcao = input ("Digite 1 para continuar o cadastro de paciente ou 2 para sair: ")
    return opcao
    
def chamaPaciente ():
       
    while True:
        opcao = input("Digite\n\n1 se deseja chamar um novo paciente\n2 Para cadastra novo paciente\n3 Para exibir lista de pacientes a serem atendidos\n0 Para sair\n\nSua escolha: ")
        if opcao == "1":
            
            if len(filaDeEspera) > 0:
                print(f"O paciente a ser atendido é o paciente {filaDeEspera[0]['nome']}")
                filaDeEspera.pop(0)
            else: 
                print("Não tem nenhum paciente cadastrado ainda na fila de atendimento")
                break
                
        elif opcao == "2":
            cadastraPaciente = inseriPacientes()
            while cadastraPaciente == "1":
                cadastraPaciente = inseriPacientes()
                
        elif opcao == "3":
            if len(filaDeEspera) == 0:
                print("Não tem nenhum paciente cadastrado na fila de atendimento.")
                return
            
            print("A lista de pacientes é\n\n")
            for nome in filaDeEspera:
                print(f"{nome['nome']}\n")
        elif opcao == "0":
            return

    
def cadastraPaciente ():
    nome = input("digite um nome pro paciente: ").strip()
    if nome == "":
        print("o nome não pode ser vazio")
        return
    idade = int(input("digite uma idade pro paciente: "))
    if idade < 0:
        print ("A idade não pode ser zero")
        return
    
    telefone = int(input("digite um telefone pro paciente: "))

    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone,
    }
    pacientes.append(paciente)
    print ("Paciente casdastrado no sistema")
    
def estaticasPaciente ():
    total = len(pacientes)
    if total == 0 :
        print("Nenhum paciente cadastrado, cadastre algum paciente para fazer a consulta")
        return

    pacienteOrdenado = sorted(pacientes, key=lambda p: p["idade"])
    
    idadeTotal = 0
    for idade in pacientes:
        idadeTotal += idade["idade"]
    
    idadeMin = pacienteOrdenado[0]["idade"]
    ultimo = len(pacienteOrdenado)
    idadeMax = pacienteOrdenado[ultimo - 1]["idade"]

    print ("Estaticas dos pacientes\n")
    print (f"Total de pacientes cadastrados: {total}")
    print(f"O paciente mais novo tem {idadeMin} anos de idade")
    print(f"O paciente mais velho tem {idadeMax} anos de idade")
    print(f"A media de idade dos pacientes é {idadeTotal/total} anos de idade")

def buscarPaciente ():
    busca = input("Digite o nome do paciente: ").strip()
    encontrado = False
    
    for paciente in pacientes:
        nomePaciente = paciente["nome"]
        if nomePaciente.lower() == busca.lower():
            print(f"O nome do paciente é {paciente['nome']} e tem a idade {paciente['idade']} o telefone para contato é {paciente['telefone']}\n")
            encontrado = True
            break

    if encontrado == False:
        print("Não consegui encontra o paciente no cadastro")
            
def listaPacientes ():
    if len(pacientes) == 0:
        print ("Nenhum paciente cadastrado")
        return
    
    print("Lista de pacientes cadastrados no sistema\n\n")
    for paciente in pacientes:
        print(f"Nome do paciente: {paciente['nome']}, idade: {paciente['idade']}, telefone para contato: {paciente['telefone']}\n")
      
def menu():
    
    while True:
        print("=== SISTEMA CLÍNICA VIDA+ ===\n\n1. Cadastrar paciente\n2. Ver estatísticas\n3. Buscar paciente\n4. Listar todos os pacientes\n5. Iniciar atendimento\n6. Sair")
        opcao = input("Digite uma Opção: ").strip()
        
        if opcao == "1":
            cadastraPaciente()
        elif opcao == "2":
            estaticasPaciente()
        elif opcao == "3":
            buscarPaciente()
        elif opcao == "4":
            listaPacientes()
        elif opcao == "5":
            chamaPaciente()
        elif opcao == "6":
            print("Sistema encerrado com sucesso, ate mais")
            break
        else: print("Opção invalida")

menu()