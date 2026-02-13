import argparse
import os
import re
from urllib.parse import urlparse, urlunparse

import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

# Lista de User-Agents mais comuns
USER_AGENTS = {
    "1": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
    "2": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "3": "Mozilla/5.0 (iPhone; CPU iPhone OS 14_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Mobile/15E148 Safari/604.1",
    "4": "Mozilla/5.0 (compatible; Bingbot/2.0; +http://www.bing.com/bingbot.htm)",
    "5": "Mozilla/5.0 (Linux; Android 10; SM-G973F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Mobile Safari/537.36"
}

def parse_args():
    parser = argparse.ArgumentParser(
        description="Requisita o HTML de um dominio e salva a resposta em arquivo."
    )
    parser.add_argument(
        "--url",
        help="URL completa (ex: https://www.exemplo.com/pagina).",
    )
    parser.add_argument(
        "--domain",
        help="Dominio sem esquema (ex: www.exemplo.com).",
    )
    parser.add_argument(
        "--scheme",
        choices=["https", "http"],
        default="https",
        help="Esquema usado quando --domain e fornecido. Padrao: https.",
    )
    parser.add_argument(
        "--agent-id",
        choices=sorted(USER_AGENTS.keys()),
        help="Numero do User-Agent predefinido.",
    )
    parser.add_argument(
        "--user-agent",
        help="User-Agent customizado (tem prioridade sobre --agent-id).",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=10,
        help="Timeout em segundos para a requisicao. Padrao: 10.",
    )
    parser.add_argument(
        "--list-agents",
        action="store_true",
        help="Lista os User-Agents disponiveis e sai.",
    )
    return parser.parse_args()


def pick_user_agent(args):
    if args.user_agent:
        return args.user_agent.strip()

    if args.agent_id:
        return USER_AGENTS[args.agent_id]

    print("\nEscolha o agente que deseja utilizar:")
    for key, agent in USER_AGENTS.items():
        print(f"{key}: {agent}")

    while True:
        agent_choice = input("\nDigite o numero do agente que deseja utilizar: ").strip()
        if agent_choice in USER_AGENTS:
            return USER_AGENTS[agent_choice]
        print("Escolha invalida. Tente novamente.")


def normalize_url(args):
    if args.url:
        url = args.url.strip()
        parsed = urlparse(url)
        if not parsed.scheme:
            raise ValueError("A URL deve incluir esquema, ex: https://")
        return url

    domain = (args.domain or "").strip()
    if not domain:
        domain = input("Qual dominio voce quer analisar? (ex: www.exemplo.com): ").strip()

    if not domain:
        raise ValueError("Dominio vazio.")

    parsed = urlparse(domain)
    if parsed.scheme:
        return domain

    return urlunparse((args.scheme, domain, "", "", "", ""))

# Função para criar o diretório de saída
def create_output_dir():
    output_dir = "output"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    return output_dir

# Função para salvar o conteúdo em um arquivo
def sanitize_filename(value):
    safe = re.sub(r"[^A-Za-z0-9._-]+", "_", value).strip("_")
    return safe or "saida"


def save_to_file(url, user_agent, content):
    parsed = urlparse(url)
    sanitized_domain = sanitize_filename(parsed.netloc or parsed.path)
    agent_token = user_agent.split(" ")[0]
    sanitized_agent = sanitize_filename(agent_token)
    filename = f"{sanitized_domain}_{sanitized_agent}.txt"
    
    output_dir = create_output_dir()
    filepath = os.path.join(output_dir, filename)

    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)

    print(f"\nA resposta foi salva em: {filepath}")

# Função principal para fazer a solicitação
def build_session():
    retry = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        raise_on_status=False,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session = requests.Session()
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session


def fetch_content(url, user_agent, timeout):
    headers = {"User-Agent": user_agent}

    try:
        with build_session() as session:
            response = session.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Erro ao tentar acessar o site: {e}")
        return None

# Execução principal do script
if __name__ == "__main__":
    args = parse_args()

    if args.list_agents:
        for key, agent in USER_AGENTS.items():
            print(f"{key}: {agent}")
        raise SystemExit(0)

    try:
        url = normalize_url(args)
    except ValueError as exc:
        print(f"Entrada invalida: {exc}")
        raise SystemExit(1)

    user_agent = pick_user_agent(args)
    content = fetch_content(url, user_agent, args.timeout)

    if content:
        save_to_file(url, user_agent, content)
