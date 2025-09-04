'''
    Autores: Glauber Almeida B. - Luis Henrique Nunes C. P.
    Turma: 2ºA DS               Data: 04/09/2025

    Pegue a Data de vencimento de um boleto e fale quantos dias falta para vencer

'''

import datetime as dt

data_atual = dt.date.today()

print(f"Insira a data de vencimento do boleto:")
dia = int(input("Dia: "))
mes = int(input("Mês: "))
ano = int(input("Ano: "))

vencimento = dt.date(day = dia, month=mes, year=ano)

dias = vencimento - data_atual 
diasrestantes = dias.days

print(f"falta {diasrestantes} dia(s) para o boleto vencer!")
