import requests
from requests.structures import CaseInsensitiveDict

url = "https://api.geoapify.com/v2/places?categories=commercial.supermarket&filter=rect%3A10.716463143326969%2C48.755151258420966%2C10.835314015356737%2C48.680903341613316&limit=20&apiKey=d8132db320a1439186bc2f9754fee383"

headers = CaseInsensitiveDict()
headers["Accept"] = "application/json"

resp = requests.get(url, headers=headers)

def categorias(ficheiro):
    categorias = []
    for line in ficheiro:
        line = line.strip()
        categorias.append(line)
    return categorias

def verificacao(categorias, cat_escolhidas):
    cat_aceites = []
    for item in cat_escolhidas:
        while item not in categorias:
            print("A categoria {} não foi aceite, escolhe outra ".format(item))
            nova = input("Escolhe outra categoria: ")
            item = nova
        
        cat_aceites.append(item)

    print("Categorias aceites!")
    return cat_escolhidas



def main():
    ficheiro = open("categories.txt", "r")
    cat_gerais = categorias(ficheiro)

    lat = float(input("Latitude: "))
    lon = float(input("Longitude: "))
    raio = float(input("Raio: "))
    
    cat_escolhidas = input("Quais são as categorias? Separa-as por uma vírgula ").lower().split(", ")
    cat_usar = verificacao(cat_gerais, cat_escolhidas)

main()