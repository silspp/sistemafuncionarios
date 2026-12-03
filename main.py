def calcular_bonus(salario):
    return salario * 0.10
def salvar_registro(nome, salario, bonus):
    with open("funcionarios.txt", "a", encoding="utf-8") as arq:
        arq.write(f"{nome};{salario:.2f};{bonus:.2f}\n")
def ler_registros():
    with open("funcionarios.txt", "r", encoding="utf-8") as arq:
        for linha in arq.readlines():
            nome, sal, bon = linha.strip().split(";")
            print(f"Funcionário: {nome} | Salário: R$ {sal} | Bônus: R$ {bon}")

nome = input("Nome do funcionário: ")
salario = float(input("Salário: R$ "))

bonus = calcular_bonus(salario)
salvar_registro(nome, salario, bonus)

print("\n--- Registros Salvos ---")
ler_registros()
