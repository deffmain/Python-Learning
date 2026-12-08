"""
Arquivo: ISBNvalidator.py
Tema: Validador de códigos ISBN-10 e ISBN-13 com tratamento de exceções

Funções praticadas:
- validate_isbn()            → confere o tamanho do código, converte os dígitos numa
                               list comprehension dentro de try/except ValueError e
                               compara o dígito verificador informado com o calculado
- calculate_check_digit_10() → soma os 9 primeiros dígitos com pesos de 10 a 2 via
                               enumerate(); 11 - soma % 11 (11 vira 0 e 10 vira 'X')
- calculate_check_digit_13() → soma os 12 primeiros dígitos com pesos 1 e 3 alternados
                               (index % 2); 10 - soma % 10 (10 vira 0)
- main()                     → lê "ISBN,tamanho" com input() e split(','), converte o
                               tamanho com int() em try/except e aceita só 10 ou 13

Conceitos praticados:
- try / except ValueError → captura caractere inválido no ISBN e tamanho não numérico
- exit()                  → encerra o programa depois de mostrar a mensagem de erro

Observação: a chamada main() está comentada no fim do arquivo; descomente-a para
executar o validador.
"""


def validate_isbn(isbn, length):
    if len(isbn) != length:
        print(f'ISBN-{length} code should be {length} digits long.')
        return
    main_digits = isbn[0:length]
    
    try:
        main_digits_list = [digit if digit == 'X' else int(digit) for digit in main_digits]
        given_check_digit = main_digits_list[length-1]
    except ValueError as e:
        print('Invalid character was found.')
        exit()
    # Calculate the check digit from other digits
    if length == 10:
        expected_check_digit = calculate_check_digit_10(main_digits_list)
    else:
        expected_check_digit = calculate_check_digit_13(main_digits_list)
    # Check if the given check digit matches with the calculated check digit
    
    
    if given_check_digit == expected_check_digit:
        print('Valid ISBN Code.')
    else:
        print('Invalid ISBN Code.')

def calculate_check_digit_10(main_digits_list):
    # Note: You don't have to fully understand the logic in this function.
    digits_sum = 0
    # Multiply each of the first 9 digits by its corresponding weight (10 to 2) and sum up the results
    for index, digit in enumerate(main_digits_list[0:-1]):
        digits_sum += digit * (10 - index)
    # Find the remainder of dividing the sum by 11, then subtract it from 11
    result = 11 - digits_sum % 11
    # The calculation result can range from 1 to 11.
    # If the result is 11, use 0.
    # If the result is 10, use upper case X.
    # Use the value as it is for other numbers.
    if result == 11:
        expected_check_digit = 0
    elif result == 10:
        expected_check_digit = 'X'
    else:
        expected_check_digit = result
    return expected_check_digit

def calculate_check_digit_13(main_digits_list):
    # Note: You don't have to fully understand the logic in this function.
    digits_sum = 0
    # Multiply each of the first 12 digits by 1 and 3 alternately (starting with 1), and sum up the results
    for index, digit in enumerate(main_digits_list[0:-1]):
        if index % 2 == 0:
            digits_sum += digit * 1
        else:
            digits_sum += digit * 3
    # Find the remainder of dividing the sum by 10, then subtract it from 10
    result = 10 - digits_sum % 10
    # The calculation result can range from 1 to 10.
    # If the result is 10, use 0.
    # Use the value as it is for other numbers.
    if result == 10:
        expected_check_digit = 0
    else:
        expected_check_digit = result
    return expected_check_digit
    
def main():
    
    user_input = input('Enter ISBN and length: ')
    values = user_input.split(',')
    if len(values) != 2:
        print('Enter comma-separated values.')
        exit()
    isbn = values[0]
    try:
        length = int(values[1])
    except ValueError as e:
        print('Length must be a number.')
        exit()
    
    if length == 10 or length == 13:
        validate_isbn(isbn, length)
    else:
        print('Length should be 10 or 13.')
#main()
