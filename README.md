# Analisador de Sites

Script simples para requisitar o HTML de um dominio usando um User-Agent escolhido e salvar a resposta em um arquivo dentro da pasta `output`.

## Requisitos

- Python 3.8+ (recomendado)
- Biblioteca `requests`

Instalacao rapida:

```
pip install -r requirements.txt
```

Se voce nao tiver um `requirements.txt` no projeto, instale diretamente:

```
pip install requests
```

## Como usar

Execute o script e siga as instrucoes no terminal:

```
python analisar_site.py
```

Fluxo basico:

1. Informe o dominio (ex: `www.exemplo.com`).
2. Escolha o User-Agent da lista.
3. O HTML retornado sera salvo em `output/`.

## Uso via linha de comando

Exemplos:

```
python analisar_site.py --domain www.exemplo.com --agent-id 2
python analisar_site.py --url https://www.exemplo.com/pagina --user-agent "MeuBot/1.0"
python analisar_site.py --domain www.exemplo.com --scheme http --timeout 20
python analisar_site.py --list-agents
```

Opcoes disponiveis:

- `--url`: URL completa com esquema.
- `--domain`: dominio sem esquema (usa `--scheme`).
- `--scheme`: `https` ou `http` (padrao: `https`).
- `--agent-id`: numero do User-Agent predefinido.
- `--user-agent`: User-Agent customizado (prioridade sobre `--agent-id`).
- `--timeout`: timeout em segundos (padrao: 10).
- `--list-agents`: lista os User-Agents disponiveis.

## Saida gerada

- Os arquivos sao salvos em `output/`.
- O nome do arquivo e composto pelo dominio e uma parte do User-Agent.
- Exemplo:

```
output/brasilescola_uol_com_br_(compatible;.txt
```

## Observacoes

- O script faz requisicao usando HTTPS por padrao.
- O timeout da requisicao e de 10 segundos.
- Erros de conexao ou status HTTP sao exibidos no terminal.
- Ha retry com backoff para erros temporarios (429/5xx).

## Melhorias sugeridas

- Salvar metadados (status code, headers, tempo de resposta) em arquivo JSON.
- Adicionar testes simples com `pytest` e mock de requests.
- Permitir baixar e salvar tambem o corpo comprimido (gzip/br) quando aplicavel.

## Estrutura do projeto

```
.
├── analisar_site.py
├── output/
│   └── (arquivos gerados)
└── README.md
```

## Licenca

Defina uma licenca se desejar distribuir este projeto.
