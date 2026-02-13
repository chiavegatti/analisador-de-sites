import os
import requests

# Lista de User-Agents mais comuns
USER_AGENTS = {
    "1": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "2": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "3": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1",
    "4": "Mozilla/5.0 (compatible; Bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "5": "Mozilla/5.0 (Linux; Android 10; SM-G973F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Mobile Safari/537.36"
}

# Função para solicitar entrada do usuário
def get_user_input():
    domain = input("Qual domínio você quer analisar? (ex: www.exemplo.com): ").strip()
    print("\nEscolha o agente que deseja utilizar:")
    for key, agent in USER_AGENTS.items():
        print(f"{key}: {agent}")
    agent_choice = input("\nDigite o número do agente que deseja utilizar: ").strip()

    # Verifica se a escolha do agente é válida
    if agent_choice not in USER_AGENTS:
        print("Escolha inválida. Tente novamente.")
        return get_user_input()

    return domain, USER_AGENTS[agent_choice]

# Função para criar o diretório de saída
def create_output_dir():
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    return output_dir

# Função para salvar o conteúdo em um arquivo
def save_to_file(domain, user_agent, content):
    # Gera o nome do arquivo usando o domínio e o user-agent
    sanitized_domain = domain.replace(".", "_")
    sanitized_agent = user_agent.split(" ")[1].replace("/", "_")
    filename = f"{sanitized_domain}_{sanitized_agent}.txt"
    
    output_dir = create_output_dir()
    filepath = os.path.join(output_dir, filename)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)

    print(f"\nA resposta foi salva em: {filepath}")

# Função principal para fazer a solicitação
def fetch_content(domain, user_agent):
    url = f"https://{domain}"
    headers = {
        "User-Agent": user_agent
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Levanta exceções para status de erro HTTP
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Erro ao tentar acessar o site: {e}")
        return None

# Execução principal do script
if __name__ == "__main__":
    # Recebe o domínio e o agente escolhido
    domain, user_agent = get_user_input()

    # Faz a requisição HTTP e obtém o conteúdo
    content = fetch_content(domain, user_agent)

    # Se a resposta for válida, salva em arquivo
    if content:
        save_to_file(domain, user_agent, content)
