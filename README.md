# Automação de tarefas com Python

Este projeto foi desenvolvido como exercício durante a Jornada Python, da Hashtag Treinamentos. O objetivo foi praticar a automação de tarefas com a biblioteca PyAutoGUI.

## Como funciona

O script principal, `ScriptCadastro.py`, abre o navegador Brave, acessa o sistema de demonstração do curso e faz login. Em seguida, usa o pandas para ler a base `produtos.csv` e preencher o formulário com os dados de cada produto.

## Arquivos

Os arquivos do projeto estão na pasta `Automações de Tarefas e Bots/`:

- `ScriptCadastro.py`: script principal, responsável por cadastrar os produtos.
- `produtos.csv`: base de dados lida pelo script principal.
- `pegar_posicao.py`: mostra a posição atual do mouse na tela, útil para descobrir as coordenadas dos cliques.
- `auxiliar.py`: testa a leitura do arquivo CSV com o pandas.

## Como executar

O script principal foi preparado para Windows e para uma resolução de tela de 1920 × 1080. Ele também pressupõe que o navegador Brave esteja instalado.

Instale as dependências com:

```bash
python -m pip install pandas pyautogui
```

Execute o script a partir da pasta do projeto para que ele encontre `produtos.csv`:

```bash
cd "Automações de Tarefas e Bots"
python ScriptCadastro.py
```

## Limitações e cuidados

A automação usa coordenadas fixas do mouse. Por isso, depende do layout do sistema e da resolução de 1920 × 1080. Mudanças no site ou na resolução podem fazer os cliques atingirem posições incorretas.

O script contém credenciais de demonstração para acessar o ambiente usado no curso. Esse ambiente e a base de dados são fictícios e servem apenas para fins de prática.

O PyAutoGUI controla o mouse e o teclado. Para interromper a execução, mova o mouse para um dos cantos da tela, que acionam o mecanismo de segurança da biblioteca.

## O que pratiquei

- Automação do mouse e do teclado com PyAutoGUI (`click`, `write`, `press` e `scroll`).
- Leitura de dados com pandas (`read_csv`, `.loc` e `.index`).
- Tratamento de campos vazios com `pd.isna`.
- Uso de um laço `for` para processar cada linha da tabela.

## Tecnologias

Python, PyAutoGUI e pandas.

## Autor

Vinicius Bandeira · [@Salling-cmd](https://github.com/Salling-cmd)
