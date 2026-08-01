nome = input("Qual é o seu nome?: ")
idade = int(input("Qual a sua idade?: "))
salario = float(input("Qual é o seu salario?: "))
emprestimo = float(input("Qual é o valor do emprestimo?: "))

if idade < 18:
    print(f"Desculpe {nome}, você não pode solicitar um empréstimo, pois é menor de idade.")

elif idade > 65:
    print(f"Desculpe {nome}, a idade máxima para solicitação de empréstimo é 65 anos.")


else:
    
    limite_maximo = salario * 10
    
    if emprestimo <= limite_maximo:
        print(f"{nome}, empréstimo APROVADO! Parabéns.")
    else:
        
        print(f"{nome}, empréstimo NEGADO. O limite máximo permitido para o seu salário é de R$ {limite_maximo:.2f}.")