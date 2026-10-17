# Projeto automoção de tarefas pelo Hashtag Treinamentos.
# Tarefa: Realizar um cadastro automático de produtos utilizando a ferramenta pyautogui

# passo 1: Abrir o sistema

import pyautogui
import time

# Definindo variável "sistema" para simplificar acesso ao URL do site.
sistema = ("https://dlp.hashtagtreinamentos.com/python/intensivao/login")

# Definindo o caminho até chegar ao site
pyautogui.PAUSE = 0.75
pyautogui.press("win")
pyautogui.write("brave")
pyautogui.press("enter")
pyautogui.write(sistema)
pyautogui.press("enter")
# Pausa para aguardar site carregar
time.sleep(3)

# Passo 2: Realizar o Login
# x=663, y=461 Cordenada do username
# x=692, y=582 Cordenada do Password
# x=968, y=665 Cordenada do botão "Login"
# Definir posições para o "clique" e realizar o login no sistema

pyautogui.click(663, 461)
pyautogui.write("EmailparaProjeto@Hashtag.com")

pyautogui.click(692, 582)
pyautogui.write("SenhaProjeto1")
pyautogui.click(968, 665)
# Pausa para carregamento do sistema.
time.sleep(4)

# passo 3: acessar o banco de dados
import pandas
import pandas as pd

tabela = pandas.read_csv("produtos.csv")
print(tabela)

# passo 4: Realizar automoçao de tarefes

# Definindo "produto" = cada linha da tabela.
# Definindo Variável "codigo", "marca"...) para cada caixa de resposta do Sistema
# "if not pd.isna(obs):" = Caso possua observação, escrever ela.
# "Tabela.loc[produto, "x"]" = Acessando o banco de dados utilizando a variável "tabela" definida no inicio, ".loc" =
# localizando quais das colunas será lida pelo script em sequência.


for produto in tabela.index:
    pyautogui.click(x=654, y=316)
    
    codigo = tabela.loc[produto, "codigo"]
    pyautogui.write(str(codigo))
    pyautogui.press("tab")

    marca = tabela.loc[produto, "marca"]
    pyautogui.write(str(marca))
    pyautogui.press("tab")

    tipo = tabela.loc[produto, "tipo"]
    pyautogui.write(str(tipo))
    pyautogui.press("tab")

    categoria = tabela.loc[produto, "categoria"]
    pyautogui.write(str(categoria))
    pyautogui.press("tab")

    preco_unitario = tabela.loc[produto, "preco_unitario"]
    pyautogui.write(str(preco_unitario))
    pyautogui.press("tab")

    custo = tabela.loc[produto, "custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab")

    obs = tabela.loc[produto, "obs"]
    if not pd.isna(obs):
      pyautogui.write(str(obs))

    pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(7000)


    # Finalizando script repetindo passo 4 utilizando o "for produtos in tabela.index"
    # Conferir resolução para iniciar Script. Projeto feito em resolução 1920x1080.
