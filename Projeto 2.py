#Autores [118638, 118971] P3G4

import requests
from requests.structures import CaseInsensitiveDict
import math

url = "https://api.geoapify.com/v2/places?categories=commercial.supermarket&filter=rect%3A10.716463143326969%2C48.755151258420966%2C10.835314015356737%2C48.680903341613316&limit=20&apiKey=d8132db320a1439186bc2f9754fee383"

headers = CaseInsensitiveDict()
headers["Accept"] = "application/json"

resp = requests.get(url, headers=headers)



def categorias(ficheiro):                          #Função para criar um dicionário com todas as categorias presentes no ficheiro 
    linhas = []
    categorias = {}
    for line in ficheiro:
        line = line.strip()
        linhas.append(line)
    for category in linhas:
        current_dict = categorias
        parts = category.split('.')
        for part in parts:                                             #Adiciona ao dicionário as subcategorias(cada parte depois de um ponto)
            current_dict = current_dict.setdefault(part, {})
    return categorias



def pedidos():                                          #Função para pedir os dados necessários ao utilizador e confirmar se eles estão dentro do esperado para a api funcionar
    while True:
        try:
            lat = float(input("Latitude: "))
            if -90 <= lat <= 90:
                break
            else:
                print("Valor não aceite para a latitude, deve estar entre -90 e 90.")

        except ValueError:
            print("Utilizaste caracteres que não são números")

    while True:
        try:
            lon = float(input("Longitude: "))
            if -180 <= lon <= 180:
                break
            else:
                print("Valor não aceite para a longitude, deve estar entre -180 e 180.")

        except ValueError:
            print("Utilizaste caracteres que não são números")

    while True:
        try:
            raio_km = float(input("Raio: "))        
            raio = raio_km * 1000                 #converte o raio de km para metros uma vez que a apisó aceita o raio em metros
            if raio > 0:
                break
            else:
                print("Valor não aceite para o raio, deve ser maior que zero.")

        except ValueError:
            print("Utilizaste caracteres que não são números")

    return lat, lon, raio



def verificacao(categorias, cat_escolhidas):                #Função para verificar se as categorias escolhidas pelo utilizador estão presentes no dicionário das categorias
    cat_aceites = []

    for cat in cat_escolhidas:
        while cat not in categorias:
            print("A categoria {} não foi aceite, escolhe outra ".format(cat))
            nova = input("Escolhe outra categoria: ").lower()
            cat = nova
        
        print("A categoria {} foi aceite!".format(cat))
        cat_aceites.append(cat)
    
    return cat_aceites



def especificar (categorias, cat_aceites):                      #Função que permite ao utilizador especificar as categorias que quer pesquisar, se quiser
    resultados_finais = []

    for item in cat_aceites:
        subcat = categorias[item]                           

        
        if subcat:                                                          #Sempre que existirem subcategorias, o utilizador pode responder se quer especificar até responder que não
            resposta = input('''Queres especificar a categoria {}?          
                (1) Não
                (2) Sim '''.format(item))
        
            if resposta == "1":
                resultados_finais.append(item)

            elif resposta == "2":
                print("As categorias disponíveis são {}".format(list(subcat.keys())))
                cat_escolhidas = input("Quais são as categorias? Separa-as por uma vírgula ").lower().split(",")
                
                cat_escolhidas = verificacao(subcat, cat_escolhidas)                    #Utiliza a função da verificação para verificar se o input faz parte das categorias possíveis

                if cat_escolhidas:
                    sub_cat_aceites = especificar(subcat, cat_escolhidas)                                   #Caso a subcategoria se verifique, a própria função especificar será usada
                    resultados_finais.extend("{}.{}".format(item, subcat) for subcat in sub_cat_aceites)    #Para o caso do utilizador quiser especificar essa categoria
        
        else:
            resultados_finais.append(item)

    return resultados_finais



def locais(lat, lon, raio, categorias):                         #Função para buscar os locais tendo em conta os pedidos e as informações do cliente
    
    api_key = '546b4b4308c146439de98098809edbbd'

    categorias = ','.join(categorias)
    #api_url = f'https://api.geoapify.com/v2/places?categories={categorias}&lat={lat}&lon={lon}&radius={raio}&apiKey={api_key}'
    api_url = f'https://api.geoapify.com/v2/places?categories={categorias}&filter=circle:{lon},{lat},{raio}&bias=proximity:{lon},{lat}&limit=100&apiKey={api_key}'
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        data = response.json()

        attractions_list = []           #Criar uma lista com as atrações
        attractions_count = 0           #O número de atrações encontradas
        total_distance = 0
        countries = set()               #Um conjunto com o nome dos países das atrações

        print("### Lista de Atrações ###\n")
        
        for attraction in data['features']:
            attractions_count += 1
            distance = attraction['properties']['distance'] if 'distance' in attraction['properties'] else 0
            distance_kms = distance / 1000
            total_distance += distance_kms

                                                                                                                    #Preenchimento dos dados com a informação da API
            name = attraction['properties']['name'] if 'name' in attraction['properties'] else 'N/A'
            country = attraction['properties']['country'] if 'country' in attraction['properties'] else 'N/A'
            street = attraction['properties']['street'] if 'street' in attraction['properties'] else 'N/A'
            city = attraction['properties']['city'] if 'city' in attraction['properties'] else 'N/A'
            postcode = attraction['properties']['postcode'] if 'postcode' in attraction['properties'] else 'N/A'
            formatted = attraction['properties']['formatted'] if 'formatted' in attraction['properties'] else 'N/A'
            location_lat = attraction['geometry']['coordinates'][1]
            location_lon = attraction['geometry']['coordinates'][0]

            if country != 'N/A':
                countries.add(country)

            attraction_info = {
            "Nome": name,
            "País": country,
            "Cidade": city,
            "Código Postal": postcode,
            "Rua": street,
            "Endereço  Completo": formatted,
            "Localização (Lat, Lon)": (location_lat, location_lon),
            "Distância à localização de partida": distance_kms
            }

            attractions_list.append(attraction_info)            #Adicionar a atração e as suas informações à lista das atrações
            
            print(f"Nome: {name}\nPaís: {country}\nCidade: {city}\nCódigo Postal: {postcode}\nRua: {street}\nEndereço Completo: {formatted}\nLocalização (Lat, Lon): ({location_lat}, {location_lon})\nDistância à localização de partida: {distance_kms} km\n")
        
        if attractions_count != 0:
            average_distance = total_distance / attractions_count                   #Distância média do ponto inicial às atrações
            print(f"Distância média às atrações: {average_distance:.3f} km")
            print(f"Total de atrações encontradas: {attractions_count}")
        else:
            print("Não foram encontradas nenhumas atrações")    
            exit(1)    

    except requests.exceptions.HTTPError as err:                    #Erros caso o o endereço não consiga ser processado ou não haja atrações
        print(f"Erro na solicitaaão HTTP: {err}")
        exit(1)
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        exit(1)

    return attractions_list, attractions_count, total_distance, countries



def filtros(attractions_list, countries):                   #Função para filtrar as atrações dadas pela API

    filtered_attractions= []
    total = 0

    print("### Filtrar Atrações ###")
    filter_option = input("Escolha uma opção de filtro (1 - Distância, 2 - País): ")


    if filter_option == '1':                                     #Ordenar as opções pela distância
        print("### Filtrar Atrações ###")
        filter_option2 = input("Escolha uma opção de filtro (1 - Crescente, 2 - Decrescente): \n ")


        if filter_option2 == '1':               #Ordenar por ordem crescente

            sorted_attractions = sorted(attractions_list, key=lambda x: x["Distância à localização de partida"])
            print("### Lista de Atrações (Ordenada por Distância Crescente) ###")

            for attraction in sorted_attractions:
                total +=1

                print(f"""Nome: {attraction.get('Nome', 'N/A')}
País: {attraction.get('País', 'N/A')}\
Cidade: {attraction.get('Cidade', 'N/A')}
Código Postal: {attraction.get('Código Postal', 'N/A')}
Rua: {attraction.get('Rua', 'N/A')}
Endereço Completo: {attraction.get('Endereço Completo', 'N/A')}
Localização (Lat, Lon): {attraction.get('Localização (Lat, Lon)', ('N/A', 'N/A'))}
Distância à localização de partida: {attraction.get('Distância à localização de partida', 'N/A')} km \n""")


        elif filter_option2 == '2':         #Ordenar por ordem decrescente

            sorted_attractions = sorted(attractions_list, key=lambda x: x["Distância à localização de partida"], reverse=True)
            print("### Lista de Atrações (Ordenada por Distância Decrescente) ###")

            for attraction in sorted_attractions:
                total +=1

                print(f"""Nome: {attraction.get('Nome', 'N/A')}
País: {attraction.get('País', 'N/A')}\
Cidade: {attraction.get('Cidade', 'N/A')}
Código Postal: {attraction.get('Código Postal', 'N/A')}
Rua: {attraction.get('Rua', 'N/A')}
Endereço Completo: {attraction.get('Endereço Completo', 'N/A')}
Localização (Lat, Lon): {attraction.get('Localização (Lat, Lon)', ('N/A', 'N/A'))}
Distância à localização de partida: {attraction.get('Distância à localização de partida', 'N/A')} km \n""")


        else:
            print("Opção de filtro inválida.")          #Caso o utilizador não introduza um valor válido



    elif filter_option == '2':                      #Filtrar as opções por um país à escolha do utilizador, caso exista mais do que um
        if len(countries) > 1:
            print(countries)
            escolha = input("Digite o país desejado para filtrar: ").lower()
        
            filtered_attractions = [                                            #Cria-se uma lista com as atrações da lista geral em que o país é o mesmo 
                {                                                               #Que o escolhido pelo utilizador para filtrar
                    "Nome": attraction_info.get("Nome", "N/A"),
                    "País": attraction_info.get("País", "N/A"),
                    "Cidade": attraction_info.get("Cidade", "N/A"),
                    "Código Postal": attraction_info.get("Código Postal", "N/A"),
                    "Rua": attraction_info.get("Rua", "N/A"),
                    "Endereço Completo": attraction_info.get("Endereço Completo", "N/A"),
                    "Localização (Lat, Lon)": attraction_info.get("Localização (Lat, Lon)", ("N/A", "N/A")),
                    "Distância à localização de partida": attraction_info.get("Distância à localização de partida", 0)

                }
                for attraction_info in attractions_list                               
                if attraction_info.get("País", "").lower() == escolha.lower()
            ]

            if not filtered_attractions:                                #Caso o utilizador escolha um país que não esteja na lista de opções dada
                print("Esse país não está entre os possíveis")

            print("\n### Lista de Atrações Filtradas ###")
            
            for attraction in filtered_attractions:

                total += 1
                print(f"""Nome: {attraction['Nome']}\nPaís: {attraction['País']}\nCidade: {attraction['Cidade']}\nCódigo Postal: {attraction['Código Postal']}\nRua: {attraction['Rua']}\nEndereço Completo: {attraction['Endereço Completo']}\nLocalização (Lat, Lon): {attraction['Localização (Lat, Lon)']}\nDistância à localização de partida: {attraction['Distância à localização de partida']} km\n""")
        
        else:
            print("Todas as atrações são apenas num país, não é preciso filtrar")


    else:
        print("Valor não aceite")   

    print(f"Total de atrações encontradas: {total}")


def main():
    ficheiro = open("categories.txt", "r")
    cat_gerais = categorias(ficheiro)

    lat, lon, raio = pedidos()

    print("As categorias disponíveis são {}".format(list(cat_gerais.keys())))           #Apresenta uma lista só com as keys do dicionário com as categorias 
    cat_escolhidas = input("Quais são as categorias? Separa-as por uma vírgula ").lower().split(",")
    cat_usar = verificacao(cat_gerais, cat_escolhidas)
    
    cat_espec = especificar(cat_gerais, cat_usar)


    lista_atracoes, total_atracoes, distancia_total, paises = locais(lat, lon, raio, cat_espec)

    if total_atracoes == "0":               #No caso da API não fornecer nenhuma atração para os dados fornecidos, o programa será terminado
        exit(1)

    filtrar = input("Deseja filtrar a sua pesquisa? (1) Sim (2) Não \n")
    
    while filtrar != "2" and filtrar != "1":
        print("Valor não aceite.")
        filtrar = input("Deseja filtrar a sua pesquisa? (1) Sim (2) Não \n")

    if filtrar == "1":
        filtro = filtros(lista_atracoes, paises)
    elif filtrar == "2":
        print("A sua pesquisa terminou!")
        exit(1)
main()