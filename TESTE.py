from tkinter import messagebox, Tk
from datetime import datetime


root = Tk()
root.withdraw()




def calcular_total_vendas(email_vendedor):
    total = 0.0
    try:
        with open("vendas.txt", "r") as f:
            for linha in f:
                if email_vendedor in linha:
                    partes = linha.split(" | ")
                    # Pegamos a última parte e limpamos o texto para sobrar só o número
                    valor_str = partes[-1].replace("Valor: R$ ", "").strip()
                    total += float(valor_str)
    except (FileNotFoundError, IndexError, ValueError):
        return 0.0
    return total


def gerar_email(nome_para_processar):
    partes = nome_para_processar.strip().title().split()
    if len(partes) >= 2:
        return f"{partes[0].lower()}.{partes[-1].lower()}@empresa.com.br"
    return f"{partes[0].lower()}@empresa.com.br"


def carregar_estoque():
    estoque = {}
    try:
        with open("produtos.txt", "r", encoding="utf-8") as f:
            for linha in f:
                # Separamos os dados pela barra vertical
                partes = linha.strip().split(" | ")
                if len(partes) == 6:
                    sku, marca, produto, cat, specs, preco = partes
                    estoque[sku] = {
                        "nome_completo": f"{marca} {produto} ({specs})",
                        "preco": float(preco)
                    }
    except FileNotFoundError:
        print("ERRO: O arquivo 'produtos.txt' não foi encontrado!")
    return estoque


def registrar_venda(email_vendedor):
    catalogo = carregar_estoque()

    print("\n" + "=" * 40)
    print(f"SISTEMA DE VENDAS - LOGADO: {email_vendedor}")
    print("=" * 40)

    codigo = input("Informe o SKU do produto: ").upper().strip()

    if codigo in catalogo:
        item = catalogo[codigo]
        print(f"\nPRODUTO: {item['nome_completo']}")
        print(f"VALOR UNITÁRIO: R$ {item['preco']:.2f}")


    else:
        print(f"\n[!] SKU {codigo} não localizado no inventário.")


def painel_vendedor(nome, email, cargo):
    # AJUSTE AQUI: Usamos '=' para atribuir o valor da meta
    meta_objetivo = 27000.00

    while True:
        total_vendas = calcular_total_vendas(email)


        porcentagem = (total_vendas / meta_objetivo) * 100 if meta_objetivo > 0 else 0

        print(f"\n" + "=" * 45)
        print(f"PAINEL OPERACIONAL - Vendedor: {nome}")
        print(f"Cargo: {cargo} | Acesso: {email}")
        print("-" * 45)
        print(f"Faturamento Atual: R$ {total_vendas:.2f}")
        print(f"Meta do Mês:      R$ {meta_objetivo:.2f}")
        print(f"Progresso:        [{porcentagem:.1f}%]")
        print("=" * 45)
        print("1. Registrar Nova Venda")
        print("2. Ver Histórico de Vendas")
        print("3. Catálogo de Produtos (Breve)")
        print("4. Sair (Logout)")

        opcao = input("\nEscolha uma operação: ")

        if opcao == "1":
            registrar_venda(email)
        elif opcao == "2":
            print("\n--- CONSULTANDO HISTÓRICO ---")
            print("Verificando arquivo 'vendas.txt'...")
            # Futuramente podemos listar as vendas aqui
        elif opcao == "3":
            print("\n" + "=" * 30)
            print("CATÁLOGO DE PRODUTOS")
            print("Sistema de consulta em desenvolvimento...")
            print("=" * 30)
        elif opcao == "4":
            print(f"Encerrando sessão de {nome}...")
            break
        else:
            print("Opção inválida!")




while True:
    print("\n" + "=" * 30)
    possui_login = messagebox.askyesnocancel("Acesso ao Sistema", "Você já possui um cadastro?")

    if possui_login is None:
        print("Sistema encerrado. Até logo!")
        break

    elif possui_login == True:
        print("\n--- INICIANDO LOGIN ---")
        email_login = input("Digite o seu e-mail: ").lower().strip()
        senha_login = input("Digite a sua senha: ")

        utilizador_autenticado = False
        try:
            with open("banco_de_dados.txt", "r") as arquivo:
                for linha in arquivo:
                    dados = linha.strip().split(" | ")
                    email_arq = dados[1].replace("Email: ", "").strip()
                    senha_arq = dados[5].replace("Senha: ", "").strip()
                    nome_v = dados[0].replace("Vendedor: ", "").strip()
                    cargo_v = dados[3].replace("Cargo: ", "").strip()

                    if email_login == email_arq and senha_login == senha_arq:
                        print(f"\nLogin bem-sucedido! Bem-vindo, {nome_v}.")
                        utilizador_autenticado = True
                        painel_vendedor(nome_v, email_login, cargo_v)
                        break

            if not utilizador_autenticado:
                print("[ERRO] Credenciais inválidas.")
        except FileNotFoundError:
            print("[AVISO] Banco de dados vazio. Realize um cadastro primeiro.")

    else:
        print("Iniciando fluxo de NOVO CADASTRO...")

        idade = int(input("Informe sua idade: "))
        while idade < 18:
            print(f"Você possui {idade} anos de idade.")
            print("REQUISITO MÍNIMO: 18 ANOS.")
            idade = int(input("Informe sua idade novamente: "))

        nome_completo = input("Informe seu nome completo: ").title()
        partes_do_nome = nome_completo.split()
        email = f"{partes_do_nome[0]}.{partes_do_nome[-1]}@empresa.com.br".lower()


        cpf_correto = False
        while not cpf_correto:
            print("\n--- VALIDAÇÃO DE CPF ---")
            base_CPF = input("Informe os 9 primeiros dígitos: ")
            informados = input("Informe os 2 dígitos verificadores: ")

            if len(base_CPF) != 9 or len(informados) != 2:
                print("Formato Incompatível!")
                continue


            numeros = [int(d) for d in base_CPF]



            soma1 = sum(n * p for n, p in zip(numeros, range(10, 1, -1)))
            d1 = (soma1 * 10 % 11) % 10

            numeros.append(d1)

            soma2 = sum(n * p for n, p in zip(numeros, range(11, 1, -1)))
            d2 = (soma2 * 10 % 11) % 10

            if f"{d1}{d2}" == informados:
                print("CPF Confirmado!")
                cpf_correto = True
            else:
                print(f"Erro nos dígitos verificadores.")

        cpf_completo = f"{base_CPF}-{informados}"


        senha = input("Crie sua senha (9 a 15 caracteres): ")
        while len(senha) < 9 or len(senha) > 15:
            print(f"Erro: Tamanho inválido ({len(senha)} caracteres).")
            senha = input("Tente novamente: ")

        cargos = {1: "Vendedor Jr. I", 2: "Vendedor Jr. II", 3: "Vendedor Pl.", 4: "Vendedor Sr."}

        novo_usuario = {
            'nome': nome_completo,
            'email': email,
            'idade': idade,
            'cargo': cargos[1],
            'documento': cpf_completo,
            'senha': senha,
        }

        linha_para_salvar = (f"Vendedor: {novo_usuario['nome']} |"
                             f" Email: {novo_usuario['email']} |"
                             f" Idade: {novo_usuario['idade']} |"
                             f" Cargo: {novo_usuario['cargo']} |"
                             f" CPF: {novo_usuario['documento']} |"
                             f" Senha: {novo_usuario['senha']}\n")

        with open("banco_de_dados.txt", "a") as arquivo:
            arquivo.write(linha_para_salvar)

        print(f"Cadastro concluído! E-mail: {novo_usuario['email']}")


        opcao = messagebox.askyesno("Cadastro Concluído", "Deseja realizar o login agora?")
        if opcao:
            print("Redirecionando para Login...")

        else:
            print("Retornando ao menu principal...")

