"""
Arquivo: PlanetClass.py
Tema: Classe com validação no construtor e representação em texto com __str__()

Conceitos praticados:
- class Planet                 → guarda name, planet_type e star de cada planeta
- Validação em __init__()      → all() com isinstance() confere se os três valores são
                                 strings; all() com len() confere se nenhum está vazio
- raise TypeError / ValueError → impede a criação de um objeto com dados inválidos
- orbit()                      → retorna uma frase dizendo em volta de qual estrela o
                                 planeta orbita
- __str__()                    → define o texto que print() mostra para o objeto
"""


class Planet():
    def __init__(self, name, planet_type, star):
        if not all(isinstance(attr, str) for attr in (name, planet_type, star)):
            raise TypeError('name, planet type, and star must be strings')
        elif not all(len(attr) > 0 for attr in (name, planet_type, star)):
            raise ValueError('name, planet_type, and star must be non-empty strings')
        self.name = name
        self.planet_type = planet_type
        self.star = star
    
    def orbit(self):
        return f'{self.name} is orbiting around {self.star}...'
    
    def __str__(self):
        return f'Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}'


planet_1 = Planet('Mercúrio', 'Rochoso', 'Sol')
planet_2 = Planet('Júpiter', 'Gigante gasoso', 'Sol')
planet_3 = Planet('Netuno', 'Gigante de gelo', 'Sol')

print(planet_1)
print(planet_2)
print(planet_3)

print(planet_1.orbit())
print(planet_2.orbit())
print(planet_3.orbit())
