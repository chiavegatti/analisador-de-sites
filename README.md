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

## Melhorias sugeridas

- Validar e normalizar o dominio (adicionar esquema quando necessario).
- Permitir escolher HTTP/HTTPS por parametro.
- Usar `argparse` para aceitar dominio e User-Agent via linha de comando.
- Adicionar retry com backoff para falhas temporarias.
- Salvar metadados (status code, headers, tempo de resposta) em arquivo JSON.
- Sanitizar o nome do arquivo para evitar caracteres invalidos no Windows.
- Adicionar testes simples com `pytest` e mock de requests.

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
