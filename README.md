# PyVISA Bode Analyzer

Sistema para caracterização automática de filtros eletrônicos utilizando comunicação VISA. O projeto controla um gerador de funções e um osciloscópio Tektronix para realizar varredura em frequência, medir sinais de entrada (CH1) e saída (CH2) e gerar automaticamente o diagrama de Bode (ganho e fase).

## Funcionalidades

* Controle do gerador de funções via PyVISA.
* Configuração automática da frequência de teste (sweep).
* Aquisição simultânea dos sinais de entrada (CH1) e saída (CH2) pelo osciloscópio.
* Conversão dos sinais adquiridos para tensão (V).
* Medição da tensão pico a pico (Vpp) em ambos os canais.
* Cálculo do ganho em dB a partir da razão entre saída e entrada.
* Cálculo da fase entre entrada e saída utilizando FFT.
* Geração automática do diagrama de Bode (magnitude e fase).

## Estrutura do Projeto

```text
.
├── main.py
├── config.py
├── function_generator.py
├── oscilloscope.py
└── README.md
```

### main.py

Responsável pela execução da caracterização do filtro:

* Realiza a varredura automática de frequências (sweep).
* Configura e controla o gerador de funções.
* Realiza aquisição simultânea dos sinais de entrada (CH1) e saída (CH2) via osciloscópio.
* Calcula ganho em dB a partir do Vpp dos sinais.
* Calcula a fase entre entrada e saída utilizando FFT.
* Armazena os resultados para construção do diagrama de Bode.
* Gera os gráficos de magnitude (ganho) e fase em função da frequência.

### function_generator.py

Classe responsável pelo controle do gerador de funções.

Funções principais:

* Configuração da forma de onda senoidal.
* Ajuste da amplitude.
* Ajuste da frequência.
* Controle da saída do gerador.

### oscilloscope.py

Classe responsável pela comunicação com o osciloscópio.

Funções principais:

* Configuração inicial do equipamento e comunicação SCPI.
* Aquisição simultânea dos canais CH1 e CH2.
* Conversão dos dados binários da forma de onda em tensão (Volts).
* Cálculo do valor pico a pico (Vpp) para análise de ganho.
* Cálculo de fase entre entrada (CH1) e saída (CH2) utilizando FFT.
* Suporte à medição de pontos para construção de diagramas de Bode (ganho e fase).

### config.py

Arquivo de configuração contendo:

* Endereço VISA do gerador de funções.
* Endereço VISA do osciloscópio.
* Frequência inicial da varredura.
* Frequência final da varredura.
* Passo da varredura.
* Amplitude do sinal de entrada.

## Requisitos

Python 3.10+

Bibliotecas:

```bash
pip install pyvisa
pip install pyvisa-py
pip install pyusb
pip install numpy
pip install matplotlib
```

## Configuração

Defina os endereços VISA dos equipamentos no arquivo `config.py`.

Exemplo:

```python
FUNCTION_GENERATOR_VISA_ADDRESS = "USB0::0x0699::0x0349::C012353::INSTR"
OSCILLOSCOPE_VISA_ADDRESS = "USB0::0x0699::0x0368::C012409::INSTR"
```

Configure também os parâmetros da varredura:

```python
START_FREQ = 100
END_FREQ = 2000
STEP_FREQ = 250
AMPLITUDE = 1
```

## Execução

Execute o programa com:

```bash
python main.py
```

ou

```bash
py main.py
```

## Funcionamento

Para cada frequência da varredura:

1. O gerador é configurado com a frequência desejada.
2. O osciloscópio executa o AutoSet.
3. A forma de onda é adquirida.
4. O valor pico a pico (Vpp) é calculado.
5. O ganho é calculado através de:

```text
Ganho (dB) = 20 × log10(Vout / Vin)
```

6. O ponto é adicionado ao diagrama de Bode.

Ao final da execução, o gráfico de ganho por frequência é exibido utilizando Matplotlib.

## Equipamentos Utilizados

* Gerador de Funções Tektronix
* Osciloscópio Tektronix TBS1052B-EDU
* Comunicação VISA via USB