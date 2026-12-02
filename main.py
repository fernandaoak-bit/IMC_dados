import banco
from imc import calcular_imc, classificar_imc

# Cores ANSI (visual de fliperama)
VERDE = "\033[92m"
AMARELO = "\033[93m"
CIANO = "\033[96m"
MAGENTA = "\033[95m"
VERMELHO = "\033[91m"
RESET = "\033[0m"


def titulo():
    print(f"""{MAGENTA}
╔══════════════════════════════════════╗
║      ★  PIXEL BMI CALCULATOR  ★      ║
║        INSERT COIN TO START          ║
╚══════════════════════════════════════╝{RESET}""")


def menu():
    print(f"""
{CIANO}  [1]{RESET} Calcular novo IMC
{CIANO}  [2]{RESET} Ver histórico
{CIANO}  [3]{RESET} Buscar por nome
{CIANO}  [0]{RESET} Sair
""")


def ler_numero(mensagem, minimo, maximo):
    """Pede um número até o usuário digitar um valor válido."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print(f"{VERMELHO}  Digite apenas números (ex: 70 ou 1.75).{RESET}")
            continue
        if valor < minimo or valor > maximo:
            print(f"{VERMELHO}  Valor fora do esperado ({minimo} a {maximo}).{RESET}")
            continue
        return valor


def novo_calculo():
    print(f"\n{AMARELO}>>> NOVO JOGADOR <<<{RESET}")
    nome = input("  Nome: ").strip()
    while not nome:
        nome = input("  O nome não pode ficar vazio. Nome: ").strip()

    peso = ler_numero("  Peso em kg (ex: 70.5): ", 1, 500)
    altura = ler_numero("  Altura em metros (ex: 1.75): ", 0.5, 2.5)

    imc = calcular_imc(peso, altura)
    classificacao = classificar_imc(imc)

    banco.salvar_calculo(nome, peso, altura, imc, classificacao)

    print(f"\n{VERDE}  ★ SCORE: IMC {imc:.2f} — {classificacao} ★{RESET}")
    print(f"{VERDE}  Resultado salvo no banco de dados!{RESET}")


def mostrar_tabela(registros):
    if not registros:
        print(f"\n{AMARELO}  Nenhum registro encontrado.{RESET}")
        return

    print(f"\n{CIANO}{'NOME':<15}{'PESO':>7}{'ALT.':>7}{'IMC':>8}  {'CLASSIFICAÇÃO':<20}DATA{RESET}")
    print("-" * 75)
    for nome, peso, altura, imc, classificacao, data_hora in registros:
        print(f"{nome:<15}{peso:>7.1f}{altura:>7.2f}{imc:>8.2f}  {classificacao:<20}{data_hora}")


def main():
    banco.criar_tabela()
    titulo()

    while True:
        menu()
        opcao = input("  Escolha uma opção: ").strip()

        if opcao == "1":
            novo_calculo()
        elif opcao == "2":
            mostrar_tabela(banco.listar_calculos())
        elif opcao == "3":
            nome = input("  Nome para buscar: ").strip()
            mostrar_tabela(banco.buscar_por_nome(nome))
        elif opcao == "0":
            print(f"\n{MAGENTA}  GAME OVER — até a próxima!{RESET}\n")
            break
        else:
            print(f"{VERMELHO}  Opção inválida.{RESET}")


if __name__ == "__main__":
    main()
