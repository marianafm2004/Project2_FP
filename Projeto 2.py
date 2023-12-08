#import requests
#from requests.structures import CaseInsensitiveDict

#url = "https://api.geoapify.com/v2/places?categories=commercial.supermarket&filter=rect%3A10.716463143326969%2C48.755151258420966%2C10.835314015356737%2C48.680903341613316&limit=20&apiKey=d8132db320a1439186bc2f9754fee383"

#headers = CaseInsensitiveDict()
#headers["Accept"] = "application/json"

#resp = requests.get(url, headers=headers)

def categorias(ficheiro):
    linhas = []
    categorias = {}
    for line in ficheiro:
        line = line.strip()
        linhas.append(line)
    for category in linhas:
        current_dict = categorias
        parts = category.split('.')
        for part in parts:
            current_dict = current_dict.setdefault(part, {})
    return categorias

def verificacao(categorias, cat_escolhidas):
    cat_aceites_inicial = ""
    cat_aceites_middle = ""
    cat_aceites_final = ""
    cat_aceites_finalmesmo = ""
    final ={}
    perguntas = True
    while perguntas == True:
        for item1 in cat_escolhidas:
            while item1 not in categorias:
                print("A categoria {} não foi aceite, escolhe outra ".format(item1))
                nova = input("Escolhe outra categoria: ").lower()
                item1 = nova
                
            cat_aceites_inicial == item1
            print("Categoria aceite!Especifica o resto da categoria. Aqui estão as especificões: ", categorias[item1])
            cat_escolhida_middle = input("Quais são as categorias?").lower()

            while cat_escolhida_middle not in categorias[item1]:
                print("A categoria {} não foi aceite, escolhe outra ".format(cat_escolhida_middle))
                nova = input("Escolhe outra categoria: ").lower()
                cat_escolhida_middle = nova
            
            cat_aceites_middle == cat_escolhida_middle

            if categorias[cat_escolhida_middle] == {""}:
                    final.setdefault(item1, cat_escolhida_middle)
                    print("Categoria aceite")

            else:

                cat_escolhida_final = input("Quais são as categorias?")
                print("Categorias aceites!Especifica o resto da categoria. Aqui estão as especificões: ", categorias[item1[cat_escolhida_middle]])

                while  cat_escolhida_final not in categorias[item1[cat_escolhida_middle]]:
                    print("A categoria {} não foi aceite, escolhe outra ".format(cat_escolhida_final))
                    nova = input("Escolhe outra categoria: ").lower()
                    cat_escolhida_final = nova
                print("Categoria aceite")
                cat_aceites_final == cat_escolhida_final

                if categorias[cat_escolhida_final] == {}:
                    final.setdefault(item1, cat_aceites_middle, cat_aceites_final)
                    print("Categoria aceite")

                else:
                    cat_escolhida_finalmesmo = input("Quais são as categorias?")
                    print("Categorias aceites!Especifica o resto da categoria. Aqui estão as especificões: ", categorias[item1[cat_escolhida_middle[cat_escolhida_final]]])
                    while  cat_escolhida_finalmesmo not in categorias[item1[cat_escolhida_middle[cat_escolhida_final]]]:
                        print("A categoria {} não foi aceite, escolhe outra ".format(cat_escolhida_finalmesmo))
                        nova = input("Escolhe outra categoria: ").lower()
                        cat_escolhida_finalmesmo = nova
                    cat_aceites_finalmesmo ==cat_escolhida_finalmesmo
                    final.setdefault(cat_aceites_inicial, cat_aceites_middle, cat_aceites_final, cat_aceites_finalmesmo)
                    print("Categoria aceite")
                    perguntas = False
            
    return final



def main():
    ficheiro = open("categories.txt", "r")
    cat_gerais = categorias(ficheiro)

    lat = float(input("Latitude: "))
    lon = float(input("Longitude: "))
    raio = float(input("Raio: "))
    
    cat_escolhidas = input("Quais são as categorias? Separa-as por uma vírgula ").lower().split(", ")
    cat_usar = verificacao(cat_gerais, cat_escolhidas)

main()