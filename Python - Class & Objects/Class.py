"""
Arquivo: Class.py
Tema: Primeira classe em Python: atributos de instância e métodos

Conceitos praticados:
- class MusicalInstrument → define o molde dos instrumentos musicais
- __init__() e self       → guarda name e instrument_type em cada objeto criado
- play()                  → método que imprime uma frase com o nome do instrumento
- get_fact()              → método que retorna uma f-string com o nome e a família
- Instanciação            → instrument_1 (Oboe) e instrument_2 (Trumpet) chamam os
                            mesmos métodos com dados diferentes
"""


class MusicalInstrument:
    def __init__(self, name, instrument_type):
        self.name = name
        self.instrument_type = instrument_type

    def play(self):
        print(f'The {self.name} is fun to play!')

    def get_fact(self):
        return f'The {self.name} is part of the {self.instrument_type} family of instruments.'

instrument_1 = MusicalInstrument('Oboe', 'woodwind')
instrument_2 = MusicalInstrument('Trumpet', 'brass')

instrument_1.play()
print(instrument_1.get_fact())

instrument_2.play()
print(instrument_2.get_fact())
