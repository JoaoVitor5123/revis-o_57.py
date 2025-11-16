# Leia idades de várias pessoas até que o usuário digite -1.
# Calcule a média das idades somente dos maiores de 18 anos.
# Se não houver maiores de idade, exiba mensagem apropriada.
soma = 0
qtd = 0
while True:
    try:
        idade = int(input("Digite uma idade (-1 para encerrar): "))
    except ValueError:
        print("⚠ Valor inválido. Tente novamente.")
        continue
    if idade == -1:
        break
    if idade < 0:
        print("⚠ Idade negativa ignorada (exceto -1).")
        continue
    if idade > 18:
        soma += idade
        qtd += 1
if qtd == 0:
    print("Não houve pessoas maiores de 18 anos.")
else:
    media = soma / qtd
    print(f"Média das idades dos maiores de 18 anos: {media:.2f}")
