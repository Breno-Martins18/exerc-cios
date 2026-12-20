'''
teste = len(["a", "b", "c"])  # fala a quantidade de itens da lista
print(teste)

teste2 = "banana".count("a")  # conta o número de letras "a"
print(teste2)

from collections import Counter
teste3 = Counter(["a", "b", "a"])  # Counter({'a': 2, 'b': 1})
print(teste3)

nums = [10, 25, 3, 40]
teste4 = sum(1 for n in nums if n >= 20)  # 2

print(teste4)

'''



def analisar_nomes(nome):
    separar_nome = nome.split()
    q_palavras = len(separar_nome)
    maior_palavra = max(separar_nome, key=len)
    quantidade_a = nome.lower().count("a")
    name_upper = nome.upper()
    caracteres = len(nome.replace(' ', ''))

    print(f"Quantidades de palavras: {q_palavras}")
    print(f"Maior palavra: {maior_palavra}")
    print(f"Quantidades de letras A: {quantidade_a}")
    print(f"Quantidades de caracteres: {caracteres}")
    print(name_upper)

receber_nome = input("Qual o seu nome completo? ")
analisar_nomes(receber_nome)