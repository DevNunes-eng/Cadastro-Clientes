
import json
NOME_ARQUIVO = "clientes.json"
def carregar_clientes():
   
    try:
        # Abre o arquivo em modo de leitura ('r') com codificação UTF-8 para suportar acentos
        with open(NOME_ARQUIVO, 'r', encoding='utf-8') as f:
            print(">>> Dados dos clientes carregados do arquivo.")
            return json.load(f)
    except FileNotFoundError:
        print(">>> Arquivo de dados não encontrado. Começando com uma lista vazia.")
        return []
    except json.JSONDecodeError:
        print(">>> Arquivo de dados corrompido ou vazio. Começando com uma lista vazia.")
        return []

def salvar_clientes(lista_de_clientes):
    with open(NOME_ARQUIVO, 'w', encoding='utf-8') as f:
        json.dump(lista_de_clientes, f, indent=4, ensure_ascii=False)
    print("\n>>> Dados salvos com sucesso no arquivo 'clientes.json'!")
clientes = []
numeroEscolhido = 7
cpfcadastrado = False
clientes = carregar_clientes()
while numeroEscolhido!=0:
      print("\n======================================")
      print("      MENU DO SISTEMA DE CLIENTES     ")
      print("======================================")
      print("1 - Adicionar novo cliente")
      print("2 - Listar todos os clientes")
      print("3 - Remover cliente")
      print("4 - Sair")
      try:
            numeroEscolhido = int(input("Digite a opção escolhida!"))
            
      except:
            print("Opção inválida!")
            continue      
      if(numeroEscolhido ==1):
       nome = input("Qual o seu nome?")
       try:
        cpf  = int(input("Qual seu CPF?"))
       except:
           print("Digite seu CPF com números inteiros!")
           continue
       else:
        cpfcadastrado = False
        for cliente in clientes:
         if cpf == cliente["Cpf"]:  
            cpfcadastrado = True
        if cpfcadastrado:
          print("CPF já cadastrado!")
        else:
            data = input("Qual sua data de nascimento?")
            profissao = input("Qual sua profissão?")

            novoCliente = {
            "Nome": nome,
            "Cpf": cpf,
            "Data": data,
            "Profissao": profissao
             }
        
         
            clientes.append(novoCliente)
            print("Cliente adicionado com sucesso!")
      if (numeroEscolhido == 2):
          if not clientes:
             print("Não há nenhum cliente cadastrado!")
          else:  
          
           for i, cliente in enumerate(clientes,start=1):
            print(f"{i} - {cliente["Nome"]}")
           while True:
            try:
             numero_cliente = int(input("Qual o número do cliente que você quer exibir ou 0 para sair do programa?"))
            except:
              print("Número do cliente com formato inválido!")
              continue
            else:
             if numero_cliente == 0:
               
               break
              
             elif 1<= numero_cliente <= len(clientes):
              clienteEscolhido = clientes[numero_cliente - 1]
              print(f"Nome: {clienteEscolhido["Nome"]}")
              print(f"CPF: {clienteEscolhido["Cpf"]}")
              print(f"Nascimento: {clienteEscolhido["Data"]}")
              print(f"Profissão: {clienteEscolhido["Profissao"]}")
              break
             else:
               print("Número do cliente não existe!")
      if (numeroEscolhido ==3):
         if not clientes:
           print("Nenhum cliente cadastrado!")
         else: 
           for i, cliente in enumerate (clientes,start=1):
              print(f"{i} - {cliente["Nome"]}")
           while True:
            try:
             numeroRemover = int(input("Digite o número do aluno que você quer remover ou 0 para voltar ao menu! "))
             if numeroRemover == 0:
              break
             elif 1<= numeroRemover <= len(clientes):
              indice = numeroRemover - 1
              clienteremovido = clientes.pop(indice)
              print(f"Cliente removido: {clienteremovido["Nome"]}")
              break
             else:
              print("Numero não tá na lista!!")
              continue
            except:
             print("Entrada inválida")
             continue
      if(numeroEscolhido == 4):
         salvar_clientes(clientes)
         break

           

            
    
    
    
    