import os
import requests
from supabase import create_client, Client
from dotenv import load_dotenv

# Carrega as variáveis de ambiente
load_dotenv()

# Configurações do Supabase
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# Configurações da Z-API
ZAPI_TOKEN = os.getenv("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = os.getenv("ZAPI_CLIENT_TOKEN")
ZAPI_INSTANCE_ID = os.getenv("ZAPI_INSTANCE_ID")
ZAPI_BASE_URL = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}"


# Função para buscar contatos no Supabase
def buscar_contatos():
    try:
        response = supabase.from_('contatos').select('*').execute()
        contatos = response.data
        return contatos
    except Exception as e:
        print(f"Erro ao buscar contatos no Supabase: {e}")
        return []

# Função para enviar a mensagem via Z-API
def enviar_mensagem(telefone, nome):
    url = f"{ZAPI_BASE_URL}/send-text"
    payload = {
        "phone": telefone,
        "message": f"Olá {nome}, tudo bem com você?"
    }
    headers = {
        "Client-Token": ZAPI_CLIENT_TOKEN  
    }
    print("Enviando payload:", payload)
    
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()  # Lança um erro para status 4xx/5xx
        print(f"Mensagem enviada com sucesso para {nome} ({telefone})!")
        return True
    except requests.exceptions.HTTPError as errh:
        print(f"Erro HTTP ao enviar mensagem para {nome}: {errh}")
        print("Resposta da API:", response.text)
    except requests.exceptions.RequestException as err:
        print(f"Erro de requisição ao enviar mensagem para {nome}: {err}")
    except Exception as e:
        print(f"Erro inesperado ao enviar mensagem para {nome}: {e}")
    return False

if __name__ == "__main__":
    contatos_para_enviar = buscar_contatos()
    
    if not contatos_para_enviar:
        print("Nenhum contato encontrado no Supabase. O script será encerrado.")
    else:
        for contato in contatos_para_enviar:
            nome = contato.get('nome')
            telefone = contato.get('telefone')
            
            if nome and telefone:
                enviar_mensagem(telefone, nome)
            else:
                print(f"Contato com dados incompletos encontrado: {contato}. Pulando...")