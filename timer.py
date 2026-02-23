import os
import time


def timer_desligar(horas, minutos):
    # Converte horas e minutos para segundos
    segundos = horas * 3600 + minutos * 60
    print(f"O PC será desligado em {horas}h {minutos}min ({segundos} segundos)...")

    # Contagem regressiva
    while segundos > 0:
        h = segundos // 3600
        m = (segundos % 3600) // 60
        s = segundos % 60
        print(f"Tempo restante: {h:02d}:{m:02d}:{s:02d}", end="\r")
        time.sleep(1)
        segundos -= 1

    # Comando para desligar o Windows
    os.system("shutdown /s /t 1")


# Exemplo interativo
print("=== Timer de desligamento do PC ===")
horas = int(input("Digite o número de horas: "))
minutos = int(input("Digite o número de minutos: "))

timer_desligar(horas, minutos)



