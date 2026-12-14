notas = []
while True:
    nota = float(input("Digite uma nota: (negativo para encerrar)"))
    if nota < 0:
        break
    notas.append(nota)
print("Quantidade de notas:", len(notas))

for nota in notas:
    print(f"{nota:.2f}", end=" ")
print()
for nota in notas[::-1]:
    print(f"{nota:.2f}")
total = 0

for nota in notas:
    total += nota

if len(notas) > 0:
    media = total / len(notas)
    print(f"Média: {media:.2f}")

    acima_media = 0

    for nota in notas:
        if nota > media:
            acima_media += 1

    print("Notas acima da média:", acima_media)

    menor = notas[0]

    for nota in notas:
        if nota < menor:
            menor = nota

    print(f"Menor nota: {menor:.2f}")

else:
    print("Nenhuma nota foi informada.")
