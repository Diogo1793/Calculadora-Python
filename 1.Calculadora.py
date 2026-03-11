def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def dividir(a, b):
    if b == 0:
        return "Erro Divisão por zero!"
    return a / b

def multiplicar(a, b):
    return a * b

#print("Escolha a operação: ")
#print("1. Somar")
#print("2. subtrair")
#print("3. multiplicar")
#print("4. Dividir")

opcao = input('''
              Escolha uma opção:
              1. Somar
              2. Subtrair
              3. Multiplicar
              4. Dividir
              Digite o número da operação desejada: ''')
num1 = float(input("Digite o primeiro numero: "))
num2 = float(input("Digite o segundo numero"))

if opcao == '1':
    print(f"Resultado: {somar(num1, num2)}")
elif opcao == '2':
    prinf(f"Resultado: {subtrair(num1, num2)}")
elif opcao == '3':
    print(f"Resultado: {multiplicar(num1, num2)}")
elif opcao == '4':
    print(f"Resultado: {dividir(num1, num2)}")
else:
    print("Opcão inválida.")