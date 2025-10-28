from funcoes import mexeTxt, tamanho 
mexeTxt("filmes", "w", "1982, TRON\n" \
"1983, WarGames\n" \
"1995, Hackers\n" \
"1999, Pirates of Silicon Valley\n" \
"2010, The Social Network\n" \
"2013, Jobs\n" \
"2014, The Imitation Game\n" \
"2014, Ex Machina\n" \
"2016, Snowden\n" \
"2018, Ready Player One")

nomesErrados=[]
nomesespaco=[]
nomes=[]
notas=[]
temporario=[]

with open("filmes", "r") as arqv:
    tudo = arqv.readlines()

for i in range(10):
    filme = tudo[i].split(", ")
    nomesErrados.append(filme[1])
    nomesespaco.append(nomesErrados[i].split("\n"))
    nomes.append(nomesespaco[i][0])
    while True:
        try:
            coletor = float(input(f"Qual a nota dada por você para o filme {nomes[i]}? \nR:"))
            if coletor<0 or coletor>10:
                print("Valor indevido. Escreva uma nota de 0 a 10, por gentileza.")
            else:
                notas.append(coletor)
                break
        except ValueError:
            print("Isso não foi um número!")
with open("filmes_avaliacao.txt", "w") as arquivo:
    for nota in range(len(notas)):
        arquivo.write(f"{nomes[nota]}\n{notas[nota]}\n")

with open("filmes_avaliacao.txt", "r") as arquivo:
    filmeynota = arquivo.readlines()
    for a in filmeynota:
        temporario.append(a.removesuffix("\n"))
    notas = []
    for item in temporario:
        if len(item) == 3:
            notas.append(item)


notasordem = sorted(notas)
with open("filmes_indicacao", "w") as arqv:
    for x in range(9, 5, -1):
        for l in range(10):
            if notasordem[x] == notas[l]:
                arqv.write(f"{temporario[l*2]} {notasordem[x]}\n")