"""
Arquivo: PinExtractor.py
Tema: Loops for aninhados para extrair um código secreto de poemas

Funções praticadas:
- pin_extractor() → para cada poema, divide o poema em linhas com split() e percorre-as com
                    enumerate(); na linha de índice i, pega o tamanho da i-ésima palavra
                    (len(words[line_index])), ou '0' se a linha não tiver palavras suficientes,
                    e junta tudo numa string adicionada à lista secret_codes

Aplicação: pin_extractor([poem, poem2, poem3]) imprime ['5202', '3346', '50000'].
"""


def pin_extractor(poems):
    secret_codes = []
    for poem in poems:
        secret_code = ''
        lines = poem.split('\n')
        for line_index, line in enumerate(lines):
            words = line.split()
            if len(words) > line_index:
                secret_code += str(len(words[line_index]))
            else:
                secret_code += '0'
        secret_codes.append(secret_code)
    return secret_codes;    

poem = """Stars and the moon
shine in the sky
white and
until the end of the night"""

poem2 = 'The grass is green\nhere and there\nhoping for rain\nbefore it turns yellow'
poem3 = 'There\nonce\nwas\na\ndragon'

print(pin_extractor([poem,poem2,poem3]))
