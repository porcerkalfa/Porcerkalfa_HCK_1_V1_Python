import urllib.request
import re
import socket
import ssl
from urllib.parse import urlparse

def scanner_definitivo(url_input):
    #Porcerkalfa , Copyright 2026 , Não é permitido 
    #Qual quer tipo de 
    #comercialização e modificação!
    url_input = url_input.strip()
    if not url_input.startswith(("http://", "https://")):
        dominio_puro = url_input.split('/')[0]
        url_alvo = "https://" + url_input
    else:
        url_alvo = url_input
        dominio_puro = urlparse(url_input).netloc

    print("\n" + "="*50)
    print("INFORMAÇÕES DE REDE")
    print("="*50)
    try:
        ip = socket.gethostbyname(dominio_puro)
        print(f"DOMÍNIO: {dominio_puro}")
        print(f"IP: {ip}")
    except:
        print(f"Não foi possível ver o DNS de: {dominio_puro}")

    contexto_vazio = ssl._create_unverified_context()
    
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    
    try:
        print(f"\nCONECTANDO EM: {url_alvo}")
        req = urllib.request.Request(url_alvo, headers=headers)
        
        with urllib.request.urlopen(req, context=contexto_vazio, timeout=10) as response:
            html = response.read().decode('utf-8', errors='ignore')

            # --- Java script  ou JS---
            scripts = re.findall(r'src=["\'](.*?\.js.*?)["\']', html)
            print("\n" + "="*50)
            print("ARQUIVOS JAVASCRIPT (.js)")
            print("="*50)
            if not scripts: print("Nenhum arquivo encontrado.")
            for s in scripts:
                print(f"JS: {s}")

            # --- HTML ---
            print("\n" + "="*50)
            print("CÓDIGO HTML")
            print("="*50)
            linhas = html.splitlines()
            for i, linha in enumerate(linhas[:150], 1):
                if linha.strip():
                    print(f"L{i}: {linha.strip()}")

    except Exception as e:
        if url_alvo.startswith("https"):
            print(f"Falha no HTTPS. Tentando via HTTP normal.")
            scanner_definitivo(url_alvo.replace("https", "http"))
        else:
            print(f"❌ ERRO: {e}")

# --- EXECUÇÃO ---
print("--- Porcerkalfa_HCK_1_V1---")
url_user = input("Digite a URL (exemplo: site.com ou https://site.com): ")
if url_user:
    scanner_definitivo(url_user)

print("\n" + "="*50)
input("Digite fechar para fechar")