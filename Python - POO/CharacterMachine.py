"""
Arquivo: CharacterMachine.py
Tema: Personagem de jogo com propriedades (@property) e validação nos setters

Conceitos praticados:
- class GameCharacter → guarda _name, _health, _mana e _level como atributos de uso interno
- @property           → getters de name, health, mana e level; name e level não têm setter
                        e por isso são somente leitura
- @health.setter      → limita a vida ao intervalo de 0 a 100
- @mana.setter        → limita a mana ao intervalo de 0 a 50
- match / case        → usa guardas (case ht if ht < 0) para escolher o valor a guardar
- level_up()          → sobe um nível, restaura vida e mana pelos setters e avisa com print()
- __str__()           → monta a ficha do personagem com uma f-string de várias linhas
"""


class GameCharacter:
    def __init__(self, name):
        self._name = name
        self._health = 100
        self._mana = 50
        self._level = 1

    @property
    def name(self):
        return self._name

    @property
    def health(self):
        return self._health
    
    @health.setter
    def health(self, new_health):
        match new_health:
            case ht if ht < 0:
                self._health = 0
            case ht if ht > 100:
                self._health = 100
            case _:
                self._health = new_health

    @property
    def mana(self):
        return self._mana

    @mana.setter
    def mana(self, new_mana):
        match new_mana:
            case mn if mn < 0:
                self._mana = 0
            case mn if mn > 50:
                self._mana = 50
            case _:
                self._mana = new_mana
    
    @property
    def level(self):
        return self._level

    def level_up(self):
        self._level += 1
        self.health = 100
        self.mana = 50
        print(f"{self.name} leveled up to {self.level}!")
    
    def __str__(self):
        return f"Name: {self.name:<}\nLevel: {self.level:<}\nHealth: {self.health:<}\nMana: {self.mana:<}"
