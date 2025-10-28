def mexeTxt(nome, tag, informacao=""):
    if tag == "w": 
        with open(nome, tag) as arquivo: 
            arquivo.write(informacao)
    elif tag == "a":
        with open(nome, tag) as arquivo:
            arquivo.write(informacao)

def tamanho(objeto):
    if objeto == list:
        jota = len(objeto)
        return jota
    else:
        with open(objeto, "r") as arquivo:
            listona = arquivo.readlines()
            jota = len(listona)
            return jota