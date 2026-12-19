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


def analisar_frase(frase):

    palavras = frase.split() 

    quantidade_palavras = len(palavras)

    maior_palavra = max(palavras, key=len)

    quantidade_a = frase.lower().count('a')

    caracteres = len(frase.replace(' ', ''))

    print(f'Quantidade de palavras: {quantidade_palavras}')
    print(f'Maior palavra: {maior_palavra}')
    print(f'Quantidade de letras A: {quantidade_a}')
    print(f'Caracteres sem espaços: {caracteres}')


texto = input('Digite uma frase: ')

analisar_frase(texto)
