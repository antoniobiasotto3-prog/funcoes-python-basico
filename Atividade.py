def verificar_acesso(idade):
    if idade >= 18:
        return True
    else:
        return False
    
#Atividade 2
    
idade = int(input("digite sua idade:"))
if verificar_acesso(idade):
    print("Acesso permitido!")
else:
    print("Acesso negado.")

    def calcular_salario_liquido(salario_bruto):
        imposto = salario_bruto * 0.10
        salario_liquido = salario_bruto - imposto
        return salario_liquido


salario_bruto = float(input("Digite seu salário: "))

resultado = calcular_salario_liquido(salario_bruto)

print(f"Salário líquido: R$ {resultado:.2f}")
    