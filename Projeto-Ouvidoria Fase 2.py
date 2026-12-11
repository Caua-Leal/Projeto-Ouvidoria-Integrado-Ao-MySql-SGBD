# Sistema de Ouvidoria - 2º estágio

# Pra Usar Esse Sistema Precisamos do arquivo operacoesbd.py (do professor abella) para falar com o mysql.

# !!!!Deixe este arquivo na MESMA pasta do operacoesbd.py!!!!

import operacoesbd
import mysql.connector
# Variáveis de conexão (troque a senha pela do seu mysql)
endereco = "localhost"
usuario = "root"
senha = "Sua Senha"
bancodedados = "ouvidoria"


# Confirma se o banco e a tabela existem; se não existirem, cria automaticamente
try:
    conexao_inicial = mysql.connector.connect(host=endereco, user=usuario, password=senha)
    cursor_inicial = conexao_inicial.cursor()

    cursor_inicial.execute("CREATE DATABASE IF NOT EXISTS " + bancodedados + " CHARACTER SET utf8mb4")
    cursor_inicial.execute("USE " + bancodedados)
    cursor_inicial.execute(
        """
        CREATE TABLE IF NOT EXISTS reclamacoes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            texto VARCHAR(500) NOT NULL,
            data_criacao DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    conexao_inicial.commit()
    cursor_inicial.close()
    conexao_inicial.close()
except mysql.connector.Error as erro:
    print(f"Erro ao preparar o banco de dados: {erro}")

# Tupla: o menu não muda durante o programa
menu = (
    "Lista De Reclamações",
    "Adicionar Reclamação",
    "Pesquisar Reclamação",
    "Remover Reclamação",
    "Quantidade De Reclamações",
    "Substituir Reclamação",
    "Sair",
)


def ler_inteiro(mensagem):
    # Repete até o usuário digitar um número
    valido = False
    while not valido:
        try:
            numero = int(input(mensagem))
            valido = True
        except ValueError:
            print("Digite apenas números, tente novamente!")
    return numero


def mostrar(linhas):
    # Cada linha vem do banco como uma tupla: (id, texto, data)
    for id_rec, texto, data in linhas:
        print(f" [{id_rec}] {texto}  ({data})")
    print()


def listar(con):
    sql = "SELECT id, texto, data_criacao FROM reclamacoes"
    reclamacoes = operacoesbd.listarBancoDados(con, sql)
    if len(reclamacoes) > 0:
        print("-Lista de Reclamações-")
        mostrar(reclamacoes)
    else:
        print("Nenhuma Reclamação Foi Encontrada")
        print()


def adicionar(con):
    texto = input("Digite a reclamação: ").strip()
    if texto == "":
        print("A reclamação não pode ficar vazia.")
    else:
        sql = "INSERT INTO reclamacoes (texto) VALUES (%s)"
        novo_id = operacoesbd.insertNoBancoDados(con, sql, (texto,))
        if novo_id is not None:
            print("Reclamação adicionada com sucesso!")
    print()


def pesquisar(con):
    resultado = operacoesbd.listarBancoDados(con, "SELECT COUNT(*) FROM reclamacoes")
    total = resultado[0][0]
    if total == 0:
        print("Nenhuma reclamação registrada.")
        print()
    else:
        palavra = input("Digite a palavra ou expressão para pesquisar: ").strip()
        sql = "SELECT id, texto, data_criacao FROM reclamacoes WHERE texto LIKE %s"
        encontrados = operacoesbd.listarBancoDados(con, sql, ("%" + palavra + "%",))
        if len(encontrados) > 0:
            print(f"{len(encontrados)} resultado(s) encontrado(s):")
            mostrar(encontrados)
        else:
            print(f'Nenhuma reclamação contém "{palavra}".')
            print()


def remover(con):
    sql = "SELECT id, texto, data_criacao FROM reclamacoes"
    reclamacoes = operacoesbd.listarBancoDados(con, sql)
    if len(reclamacoes) == 0:
        print("Nenhuma reclamação encontrada")
        print()
    else:
        mostrar(reclamacoes)
        id_remover = ler_inteiro("Digite o ID da reclamação a ser removida: ")
        sql = "DELETE FROM reclamacoes WHERE id = %s"
        linhas_afetadas = operacoesbd.excluirBancoDados(con, sql, (id_remover,))
        if linhas_afetadas > 0:
            print("Reclamação Removida Com Sucesso!")
        else:
            print("ID informado é inválido.")
        print()


def quantidade(con):
    resultado = operacoesbd.listarBancoDados(con, "SELECT COUNT(*) FROM reclamacoes")
    total = resultado[0][0]
    print("Atualmente tem(os)", total, "Reclamações")
    print()


def substituir(con):
    sql = "SELECT id, texto, data_criacao FROM reclamacoes"
    reclamacoes = operacoesbd.listarBancoDados(con, sql)
    if len(reclamacoes) == 0:
        print("Nenhuma reclamação encontrada")
        print()
    else:
        mostrar(reclamacoes)
        id_troca = ler_inteiro("Digite o ID da reclamação que deseja trocar: ")

        # Lista com os IDs existentes, para conferir o que o usuário digitou
        ids_validos = []
        for linha in reclamacoes:
            ids_validos.append(linha[0])

        if id_troca in ids_validos:
            novo_texto = input("Digite a nova reclamação: ").strip()
            if novo_texto == "":
                print("A reclamação não pode ficar vazia.")
            else:
                sql = "UPDATE reclamacoes SET texto = %s WHERE id = %s"
                linhas_afetadas = operacoesbd.atualizarBancoDados(con, sql, (novo_texto, id_troca))
                if linhas_afetadas > 0:
                    print("Reclamação atualizada!")
                else:
                    print("Nenhuma alteração foi feita.")
        else:
            print("ID inválido! Escolha um dos IDs da lista.")
        print()


# ---------- PROGRAMA PRINCIPAL ----------
print()
print("Bem-Vindo Ao Sistema De Ouvidoria!")
print()

con = operacoesbd.criarConexao(endereco, usuario, senha, bancodedados)

if con is None:
    print("Não foi possível conectar ao banco. Confira os dados de conexão")
    print("E se o banco e a tabela já foram criados no mysql.")
else:
    opcao = -1
    while opcao != 7:
        for i, nome in enumerate(menu, start=1):
            print(f"{i}) {nome}")
        print()
        opcao = ler_inteiro("Digite a opção para prosseguir: ")
        print()

        if opcao == 1:
            listar(con)
        elif opcao == 2:
            adicionar(con)
        elif opcao == 3:
            pesquisar(con)
        elif opcao == 4:
            remover(con)
        elif opcao == 5:
            quantidade(con)
        elif opcao == 6:
            substituir(con)
        elif opcao != 7:
            print("Opção inválida, tente novamente!")
            print()

    operacoesbd.encerrarConexao(con)
    print("Obrigado por usar o sistema. B)")
