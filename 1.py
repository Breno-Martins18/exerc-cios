
n = input("aluno: ")
n1 = int(input("PRIMEIRA NOTA: "))
n2 = int(input("SEGUNDA NOTA: "))
n3 = int(input("TERCEIRA NOTA: "))

def name(nome, n1, n2, n3):
    
    media = (n1 + n2 + n3) / 3
    if media >= 7:
        print(f"{nome}, você foi aprovado com {media} de média")
    else:
        print(f"{nome}, você tirou {media} e ficou de recuperação")

    
name(n, n1, n2, n3)