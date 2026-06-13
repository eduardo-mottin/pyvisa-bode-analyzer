import pyvisa as visa
from config import FUNCTION_GENERATOR_VISA_ADDRESS, AMPLITUDE

class FunctionGenerator:

    def __init__(self, address=None):
        rm = visa.ResourceManager()
        self.generator = rm.open_resource(address or FUNCTION_GENERATOR_VISA_ADDRESS)

        # === Configuração inicial ===

        # Define a forma de onda para senoidal
        self.generator.write("FUNCtion SINusoid")

        # Define a amplitude
        self.generator.write(f"VOLTage {AMPLITUDE}")

        # Define a saída para High Z
        self.generator.write("OUTPut:IMPedance INFinity")

        # Liga a saída
        self.generator.write("OUTPut ON")

    def set_frequency(self, frequency):
        # Define a frequência
        self.generator.write(f"FREQuency {frequency}")

    def close(self):
        # Desliga a saída
        self.generator.write("OUTPut OFF")

        # Fecha a conexão visa
        self.generator.close()