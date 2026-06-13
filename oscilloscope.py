import pyvisa as visa
import numpy as np
from config import OSCILLOSCOPE_VISA_ADDRESS

class Oscilloscope:

    def __init__(self, address=None):
        rm = visa.ResourceManager()
        self.scope = rm.open_resource(address or OSCILLOSCOPE_VISA_ADDRESS)

        # === Configuração inicial ===

        # Configuração da comunicação
        self.scope.timeout = 10000 # ms
        self.scope.encoding = 'latin_1'
        self.scope.read_termination = '\n'
        self.scope.write_termination = None

        # Limpa e reseta as configurações
        self.scope.write('*cls')
        self.scope.write('*rst')

        # Executa o autoset
        self.scope.write('autoset EXECUTE')

        # === Configuração de IO ===

        # Define como o dado vai ser recebido
        self.scope.write('header 0')
        self.scope.write('data:encdg RIBINARY')

        # Obtêm o número de pontos do formato da onda
        record = int(self.scope.query('wfmpre:nr_pt?'))

        # Para a leitura quando obter a quantidade de pontos da onda
        self.scope.write('data:stop {}'.format(record))

        # Define 1 byte por amostra
        self.scope.write('wfmpre:byt_nr 1')

        # === Configura a aquisição de dados ===

        # Define o modo de aquisição por média
        self.scope.write("ACQuire:MODe AVErage")
        self.scope.write("ACQuire:NUMAVg 16")
        
        # Aquisição única
        self.scope.write('acquire:stopafter SEQUENCE')
        
        # Inicia a primeira amostra
        self.scope.write('data:start 1')

    def __get_wave(self):
        # Obtêm dados da curva
        bin_wave = self.scope.query_binary_values(
            'curve?', datatype='b', container=np.array
        )

        # Recebe os dados das escalas
        vscale = float(self.scope.query('wfmpre:ymult?')) # Escala da tensão
        voff = float(self.scope.query('wfmpre:yzero?')) # Tensão de referência
        vpos = float(self.scope.query('wfmpre:yoff?')) # Posição de referência

        # Converte a onda de binário para double
        wave = np.array(bin_wave, dtype='double')

        # Obtêm a onda formatada
        return (wave - vpos) * vscale + voff

    def acquire_channels(self):
        # Define o estado para parado
        self.scope.write('acquire:state 0')

        # Executa o autoset
        self.scope.write('autoset EXECUTE')

        # Define o estado para iniciar
        self.scope.write('acquire:state 1')

        # Sincroniza dados com o osciloscópio e espera os dados serem obtidos
        self.scope.query('*opc?')

        # Obtêm onda do canal 1
        self.scope.write('data:source CH1')
        ch1 = self.__get_wave()

        # Obtêm onda do canal 2
        self.scope.write('data:source CH2')
        ch2 = self.__get_wave()

        dt = float(self.scope.query('wfmpre:xincr?'))

        return ch1, ch2, dt

    def get_vpp(self):
        ch1, ch2, _ = self.acquire_channels()

        return {
            "CH1": np.max(ch1) - np.min(ch1),
            "CH2": np.max(ch2) - np.min(ch2)
        }

    def get_phase(self):
        ch1, ch2, dt = self.acquire_channels()

        # Remove componente DC dos sinais para evitar interferência na FFT
        x = ch1 - np.mean(ch1)
        y = ch2 - np.mean(ch2)

        N = len(x) # número de amostras
        fs = 1 / dt # frequência de amostragem (Hz)

        # Aplica FFT nos dois sinais (domínio da frequência)
        X = np.fft.fft(x)
        Y = np.fft.fft(y)

        # Gera vetor de frequências correspondente à FFT
        freqs = np.fft.fftfreq(N, d=dt)

        # Encontra o índice da frequência dominante no sinal de entrada (CH1)
        idx = np.argmax(np.abs(X[1:N//2])) + 1

        # Calcula a diferença de fase entre saída (CH2) e entrada (CH1)
        phase = np.angle(Y[idx]) - np.angle(X[idx])

        # Converte fase de radianos para graus
        return np.degrees(phase)

    def close(self):
        # Define o estado para parado
        self.scope.write('acquire:state 0')

        # Fecha a conexão visa
        self.scope.close()