#primeira coisa ao criar um projeto é escrever em portugues o que ele vai resolver e seu passo a passo
#nesse treinamento vamos pegar uma lista de produtos e cadastrar em um site.


#passo 1: abrir o chrome e o site escolhido
#passo 2: fazer login
#passo 3: cadastrar um item
#passo 4:automatizar o processo. 

import pyautogui   #biblioteca que simula mouse e teclado
import pandas as pd # biblioteca que manipula tabelas
import time

pyautogui.PAUSE = 0.8
#pyautogui.Write() escreve algo
#puautogui.click() clica 
#pyautogui.press() pressiona uma tecla
#pyautogui.hotkey() combinação de teclas

#passo 1

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
pyautogui.click(x=708, y=375)
#passo2 
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab")
pyautogui.write("xerecaatomica")
pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.press("tab")
tabela = pd.read_csv("produtos.csv") #chamamos a biblioteca pandas e lemos o arquivo csv

for linhas in tabela.index:  # percorremos as colunas do dataframe
    #podemos adicionar o valor em uma variável e depois usar essa variável
    codigo = str(tabela.loc[linhas,"codigo"]) # pegamos o primeiro valor da coluna codigo e guardamos na variavel codigo
    pyautogui.click(x=798, y=255)
    pyautogui.write(codigo)  # escrevemos o valor da variavel codigo
    pyautogui.press("tab")
    #ou podemos escrever diretamente o valor da tabela
    pyautogui.write(str(tabela.loc[linhas, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linhas, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linhas, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linhas, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linhas, "custo"]))
    pyautogui.press("tab")  # passamos para o próximo campo
    obs = tabela.loc[linhas, "obs"]
    if pd.isna(obs):
        obs = ""
        pyautogui.press("tab")
    else:
        pyautogui.write(str(obs))  # escrevemos o valor da variavel obs
        pyautogui.press("tab")  # passamos para o próximo campo
    pyautogui.press("enter")  # clicamos no botão de cadastrar

    # dar scroll de tudo pra cima
    pyautogui.scroll(5000)
    time.sleep(2)  # espera 1 segundo para o próximo cadastro

"""print(tabela)
print(codigo)
print(type(codigo))
time.sleep(3)"""