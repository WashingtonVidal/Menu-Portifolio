import os
import pyautogui
import time
import streamlit as st
from time import sleep
import pandas as pd


#Escolhas apresentadas ao usuario assim que o programa inicia
print("Escolha oque quer fazer:")
sleep(1)
print("Opção 1: Calculadora")
print("Opção 2: Youtube")
print("Opção 3: Analise basica de arquivos CSV")
print("Opção 4: Sair")

#Usuario escolhe uma das 2 opções acima
escolha=input("Selecione uma opção: ")


#função para acessar uma calculadora no terminal do python
def calculadora():
#Variaveis coletando os valores e o tipo de operação
    resultado= int(input("Digite o primeiro numero: "))
    while True:
        operacao= input("Selecione qual operação: ")
        numero2= int(input("Digite o segundo numero: "))

    
        #Modelo condicional para definir a operação matematica utilizada
        
        if operacao==("+"):
            resultado= resultado+numero2
            print("O resultado é:",(resultado))

        elif operacao==("-"):
            resultado= resultado-numero2
            print("O resultado é:",(resultado))

        elif operacao==("*"):
            resultado= resultado*numero2
            print("O resultado é:",(resultado))

        elif operacao==("/"):
            resultado= resultado/numero2
            print("O resultado é:",(resultado))

        elif operacao==("**"):
            resultado= resultado**numero2
            print("O resultado é:",(resultado))

        else:
            print("Desculpe mas você não digitou uma operação valida")
        continue
    

                
#Função para entrar no youtube
def youtube():
    pyautogui.press('win')
    sleep(2)
    pyautogui.write('opera')
    sleep(2)
    pyautogui.press('enter')
    sleep(2)
    pyautogui.write('www.youtube.com')
    sleep(2)
    pyautogui.press('enter')

#Função para analise basica de arquivos CSV
def analisarcsv():

    arquivo=input("digite o caminho do arquivo: ").strip('"')
    df=pd.read_csv(arquivo, sep=";")

    print(df.describe())


#Caso o usuario escolha a opção 1, o codigo ira puxar a função calculadora
if escolha == ("1"):
    calculadora()
#Caso o usuario escolha a opção 2, o codigo ira puxar a função youtube
elif escolha ==("2"):
    youtube()
#Caso o usuario escolha a opção 3, o codigo ira puxar a função analisarcsv
elif escolha ==("3"):
    analisarcsv()
#Caso o usuario escolha a opção 4, o codigo ira encerrar
else: 
    escolha == ("4")
    print("Até a proxima")
    exit