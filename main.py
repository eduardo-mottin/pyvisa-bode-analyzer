import numpy as np
import matplotlib.pyplot as plt
from time import sleep
from function_generator import FunctionGenerator
from oscilloscope import Oscilloscope
from config import START_FREQ, END_FREQ, STEP_FREQ, AMPLITUDE, GENERATOR_SETTLING_TIME

# Gera instância de ambas as classes
generator = FunctionGenerator()
scope = Oscilloscope()

# Cria um range de frequências
frequencies = np.arange(START_FREQ, END_FREQ + STEP_FREQ, STEP_FREQ)

# Array para armazenar ganhos
gains = []

# Array para armazenar a fase
phases = []

try:

    for freq in frequencies:
        # Configura o gerador de função para a frequência
        generator.set_frequency(freq)

        # Espera o sinal estabilizar
        sleep(GENERATOR_SETTLING_TIME)

        vpp = scope.get_vpp()

        # Obtêm a tensão de pico da saída pelo osciloscópio
        vin = vpp["CH1"]

        # Obtêm a tensão de pico da saída pelo osciloscópio
        vout = vpp["CH2"]

        # Faz o cálculo do ganho em db
        gain_db = 20 * np.log10( vout / ( 2 * AMPLITUDE ) )

        # Adiciona o ganho ao array
        gains.append(gain_db)

        # Obtêm a fase
        phase = scope.get_phase()

        # Adiciona a fase ao array 
        phases.append(phase)

        # Informa o valor no terminal
        print(
            f"{freq:10.2f} Hz | "
            f"Gain: {gain_db:7.2f} dB | "
            f"Phase: {phase:7.2f}°"
        )

finally:
    # Finaliza a comunicação VISA   
    generator.close()
    scope.close()

# Plota um gráfico de "Ganho x Frequência" com os valores
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)

ax1.semilogx(frequencies, gains)
ax1.set_ylabel("Ganho (dB)")
ax1.grid(True, which="both")

ax2.semilogx(frequencies, phases)
ax2.set_ylabel("Fase (°)")
ax2.set_xlabel("Frequência (Hz)")
ax2.grid(True, which="both")

plt.show()