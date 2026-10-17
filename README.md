# Automação de Tarefas com Python

Este projeto foi um experimento que fiz durante a Jornada Python da Hashtag Treinamentos para entender, na prática, como funciona a automação de tarefas com `pyautogui`.

## Como foi o projeto

A ideia era automatizar um cadastro de produtos, uma tarefa repetitiva que seria cansativa de fazer manualmente. O script abre o navegador, acessa o sistema, faz o login e, usando o `pandas`, lê uma base de produtos em CSV. Para cada linha da tabela, ele preenche os campos do formulário e envia o cadastro, repetindo o processo até o último produto.

## Arquivos

- `Projeto Hashtag.py`: script principal com a automação completa
- `produtos.csv`: base de produtos que será cadastrada
- `pegar_posicao.py`: auxiliar que mostra a posição do mouse (x e y) na tela, usado para descobrir as coordenadas dos cliques
- `auxiliar.py`: auxiliar para testar a leitura do CSV com o pandas

## Importante saber

Este script não é uma ferramenta para cadastrar produtos em qualquer site. Ele funciona com cliques em posições fixas da tela (coordenadas x e y), então foi feito para um layout específico, na resolução 1920x1080. Em outro site, ou até no mesmo com outra resolução, as posições mudam e a automação falha.

Não existe login certo para realizar o acesso ao sistema, portanto o login não precisa ser um em específico.

Além disso, tanto o site quanto o banco de dados são fictícios, disponibilizados pelo curso apenas para praticar.

Como o `pyautogui` assume o controle do mouse e do teclado, dá pra interromper a automação a qualquer momento levando o mouse até um dos cantos da tela (failsafe do `pyautogui`).

## O que eu pratiquei

- Automação de mouse e teclado com `pyautogui` (`click`, `write`, `press`, `scroll`)
- Leitura de bases de dados com `pandas` (`read_csv`, `.loc`, `.index`)
- Tratamento de campos vazios com `pd.isna`
- Uso de laço `for` para repetir o fluxo em cada linha da tabela

## Tecnologias

Python, PyAutoGUI e pandas.

## Autor

Vinicius Bandeira · [@Salling-cmd](https://github.com/Salling-cmd)
