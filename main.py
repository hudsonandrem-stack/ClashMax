import requests
import os
from urllib.parse import quote


TOKEN = os.getenv("CLASH_API_TOKEN") #acesso o token pela váriavel de ambiente POWERSHELL 
#$env:CLASH_API_TOKEN = "SEU_TOKEN_AQUI"

if not TOKEN:
    print("TOKEN Não encontrada")
    #exit()
    raise SystemExit #para melhor controle da saída

headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": "application/json",
    }

def get_player(tag_user):

    if not tag_user.startswith("#"):
        tag_user = "#"+tag_user
    
    tag_user = quote(tag_user, safe="")#quote já codifica para URL sem precisar de replace

    url = f"https://api.clashroyale.com/v1/players/{tag_user}"


    try:
        response = requests.get(url,headers=headers, timeout= 10)
        response.raise_for_status()
    
        data = response.json() #parse JSON into a python dict

        return data # se a resposta der certo, o try para aqui. Sem precisar do return no final

    except requests.exceptions.Timeout:
        print('A API demorou muito tempo para responder')
        return None


    except requests.exceptions.HTTPError as e:
        print(f"Erro HTTP: {e}")
        return None


    except requests.exceptions.RequestException:
        print('Erro na requisição')
        return None



def main():
    #strip remove espaços desnecessários
    tag_user = input('Digite a sua TAG: ').upper().strip()
    data = get_player(tag_user)

    if data is None:
        return #encerra aqui, sem precisar de if percorrendo o código todo, e ele para aqui, 
        #sem precisar percorrer o restante do código sendo data == None


    clan = data.get("clan") or {} # dicionário vazio se o usuário não tiver um clã
    trophies = data.get("trophies")
    player = data.get("name")
    badges = data.get("badges") or []




    #iterar até encontrar o emblema yars, pois não é uma lista ordendada, muda para cada player
    #next precisa de um iterador e conclui até uma condição ser feita ou o segundo termo
    years_badge = next(
        (badge for badge in badges
        if badge.get("name") == "YearsPlayed" ), None
    ) # A , funciona como or

    yars_old = years_badge.get("level") if years_badge else "Não Informado"

    print(
        f'\nJogador: {player}\n'
        f'Troféus: {trophies}\n'
        f'Clã: {clan.get("name", "Sem Clã")}\n'#lembrando que 
        f'Tempo de jogo: {yars_old} Anos')

if __name__ == "__main__":
    main()


#__name__: é uma variável especial criada pelo Python.
#"__main__": é o valor que __name__ recebe quando você executa aquele arquivo diretamente.
#main(): chama a função principal do programa.

#Sem o .raise_for_status(), o requests.get() não lança erro quando a API responde 404 ou 403.
#O programa continuaria rodando e só falharia mais adiante (por exemplo, 
#tentando ler campos inexistentes no JSON ou assumindo que a requisição deu certo).