# Python — Tratamento de Erros

> Anotações práticas sobre mensagens de erro comuns (`SyntaxError`, `NameError`, `TypeError`, `IndexError` e `AttributeError`), tratamento de exceções com `try`, `except`, `else` e `finally` (múltiplas exceções e o objeto de exceção com `as`) e a instrução `raise` (relançar exceções, exceções personalizadas, encadeamento com `from` e `assert` × `raise`).

---

## Mensagens de erro comuns

Ao escrever código Python, é comum encontrar erros. Entender esses erros é fundamental para depurar seu código rápida e eficientemente. Essas mensagens dizem exatamente o que deu errado, se você souber como lê-las.

Erros comuns em Python incluem `SyntaxError`, `NameError`, `TypeError`, `IndexError` e `AttributeError`. Eles ocorrem quando o Python não entende seu código ou quando sua lógica não corresponde aos dados com os quais você está trabalhando.

### SyntaxError

Aqui está um exemplo de um `SyntaxError`:

```python
print("Hello, world!"
# SyntaxError: '(' was never closed
```

Esta linha está faltando um parêntese de fechamento. Python gera um `SyntaxError` porque o código não segue as regras de sintaxe corretas.

### NameError

Aqui está um exemplo de um `NameError`:

```python
print(name)
# NameError: name 'name' is not defined
```

Você está tentando imprimir uma variável que ainda não foi definida. Python gera um `NameError` quando não consegue encontrar uma variável com esse nome.

### TypeError

Aqui está um exemplo de um `TypeError`:

```python
5 + "5"
# TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

Você não pode somar um inteiro e uma string juntos. Python gera um `TypeError` quando você tenta realizar uma operação em tipos de dados incompatíveis.

### IndexError

Aqui está um exemplo de um `IndexError`:

```python
my_list = [1, 2, 3]
print(my_list[5])
# IndexError: list index out of range
```

Você está tentando acessar um índice que não existe na lista. Python gera um `IndexError` quando você ultrapassa os limites.

### AttributeError

Aqui está um exemplo de um `AttributeError`:

```python
num = 42
num.append(5)
# AttributeError: 'int' object has no attribute 'append'
```

O objeto `int` não possui um método `append()`. Python gera um `AttributeError` quando você tenta usar um método ou propriedade que não existe para esse tipo de dado.

### Resumo

| Erro             | Quando acontece                                              | Exemplo          |
| ---------------- | ------------------------------------------------------------ | ---------------- |
| `SyntaxError`    | o código não segue as regras de sintaxe                      | `print("Hi"`     |
| `NameError`      | o nome (variável, função) não foi definido                   | `print(name)`    |
| `TypeError`      | operação entre tipos incompatíveis                           | `5 + "5"`        |
| `IndexError`     | índice fora dos limites da sequência                         | `[1, 2, 3][5]`   |
| `AttributeError` | o método ou propriedade não existe para aquele tipo de dado  | `(42).append(5)` |

---

## Tratamento de exceções

Em Python, o tratamento de exceções é uma parte fundamental para escrever programas robustos e tolerantes a falhas. Ele permite que você antecipe, capture e responda a erros de forma estruturada.

Tratamento de exceções é o processo de capturar e gerenciar erros que ocorrem durante a execução de um programa, para que seu código não trave inesperadamente.

### try e except

Python fornece os blocos `try`, `except`, `else` e `finally` para tratar erros de forma elegante. Aqui está um exemplo básico:

```python
try:
    x = 10 / 0
except ZeroDivisionError:
    print("You can't divide by zero!")  # You can't divide by zero!
```

- `try`: O bloco de código onde você antecipa que um erro possa ocorrer.
- `except`: Este bloco é executado se um erro do tipo especificado for levantado dentro do bloco `try`.
- Neste caso, dividir por zero gera um `ZeroDivisionError`, que é então capturado e tratado.

### else e finally

E aqui está um exemplo mostrando também como usar os blocos `else` e `finally`:

```python
try:
    x = 10 / 2
except ZeroDivisionError:
    print("You can't divide by zero!")
else:
    print('Division successful:', x)  # Division successful: 5.0
finally:
    print('This block always runs.')  # This block always runs.
```

- `else`: Executa se nenhuma exceção for levantada no bloco `try`.
- `finally`: Executa sempre, independentemente de uma exceção ter ocorrido ou não. Útil para tarefas de limpeza como fechar arquivos ou liberar recursos.

### Múltiplas exceções

Você também pode capturar múltiplas exceções com blocos `except` separados:

```python
try:
    number = int('abc')
    result = 10 / number
except ValueError:
    print('That was not a valid number.')  # That was not a valid number.
except ZeroDivisionError:
    print("Can't divide by zero.")
```

Ao usar cláusulas `except` separadas, você pode tornar suas respostas de erro mais específicas e úteis.

### O objeto de exceção com as

Você também pode usar o objeto de exceção, que normalmente é renomeado para outro nome com a palavra-chave `as`. Aqui estamos usando `e` como um alias para o objeto de erro:

```python
try:
    x = 1 / 0
except ZeroDivisionError as e:
    print(f'Error occurred: {e}')  # Error occurred: division by zero
```

Usar `e` permite acessar a mensagem de erro real ou o objeto para registro ou depuração.

Você também pode capturar múltiplas exceções em uma única cláusula `except` especificando as exceções como uma tupla:

```python
try:
    number = int(input('Enter a number: '))
    result = 10 / number
except (ValueError, ZeroDivisionError) as e:
    print(f'Error occurred: {e}')
```

O tratamento de exceções permite que seus programas se recuperem de erros de forma elegante. Ao usar `try`, `except`, `else` e `finally`, você pode antecipar problemas potenciais e construir aplicações mais resilientes.

### Resumo

| Bloco     | Quando executa                                              |
| --------- | ----------------------------------------------------------- |
| `try`     | sempre; é o código que pode gerar o erro                    |
| `except`  | só se o `try` levantar uma exceção do tipo indicado         |
| `else`    | só se o `try` terminar sem nenhuma exceção                  |
| `finally` | sempre, com ou sem exceção (limpeza, fechar recursos)       |

---

## A instrução raise

Em Python, a instrução `raise` é uma ferramenta poderosa que permite disparar manualmente exceções no seu código. Ela oferece controle sobre quando e como os erros são gerados, permitindo que você crie condições de erro personalizadas e imponha um comportamento específico do programa.

A instrução `raise` é usada para lançar explicitamente uma exceção em qualquer ponto do seu programa, permitindo que você sinalize que uma condição de erro ocorreu ou que certos requisitos não foram atendidos.

### Lançando uma exceção

A declaração `raise` do Python pode ser usada de várias maneiras para disparar exceções. No seu nível mais básico, você pode lançar exceções internas ou criar mensagens de erro personalizadas. Aqui está um exemplo simples:

```python
def check_age(age):
    if age < 0:
        raise ValueError('Age cannot be negative')
    return age

try:
    check_age(-5)
except ValueError as e:
    print(f'Error: {e}')  # Error: Age cannot be negative
```

Você pode ver aqui que `raise` é a palavra-chave que dispara uma exceção.

Neste exemplo, estamos gerando um `ValueError` com uma mensagem personalizada quando uma idade inválida é fornecida.

### Relançando a exceção atual

A instrução `raise` também pode ser usada para relançar a exceção atual, o que é particularmente útil no tratamento de exceções:

```python
def process_data(data):
    try:
        result = int(data)
        return result * 2
    except ValueError:
        print('Logging: Invalid data received')
        raise  # Relança o mesmo ValueError

try:
    process_data('abc')
except ValueError:
    print('Handled at higher level')

# Logging: Invalid data received
# Handled at higher level
```

Aqui a palavra-chave `raise` (sem argumentos) relança a exceção atual que está sendo tratada.

Isso permite que você registre ou execute a limpeza enquanto ainda propaga o erro pela pilha de chamadas.

### Exceções personalizadas

Você pode criar e lançar exceções personalizadas definindo suas próprias classes de exceção:

```python
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f'Insufficient funds: ${balance} available, ${amount} requested')

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    new_balance = withdraw(100, 150)
except InsufficientFundsError as e:
    print(f'Transaction failed: {e}')
    # Transaction failed: Insufficient funds: $100 available, $150 requested
```

Aqui você pode ver classes de exceção personalizadas que herdam de `Exception` ou suas subclasses.

Você aprenderá mais sobre classes e herança em lições futuras. Por enquanto, saiba que esta é uma forma de criar suas próprias exceções com lógica personalizada.

### Encadeando exceções com from

A declaração `raise` também pode ser usada com a palavra-chave `from` para encadear exceções, mostrando a relação entre diferentes erros:

```python
def parse_config(filename):
    try:
        with open(filename, 'r') as file:
            data = file.read()
            return int(data)
    except FileNotFoundError:
        raise ValueError('Configuration file is missing') from None
    except ValueError as e:
        raise ValueError('Invalid configuration format') from e

config = parse_config('config.txt')
```

Aqui você pode ver que `raise ... from None` suprime o contexto da exceção original (saída quando `config.txt` não existe):

```text
Traceback (most recent call last):
  File "main.py", line 11, in <module>
    config = parse_config('config.txt')
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "main.py", line 7, in parse_config
    raise ValueError('Configuration file is missing') from None
ValueError: Configuration file is missing
```

E `raise ... from e` encadeia a nova exceção à original, preservando o histórico do erro (saída quando `config.txt` existe, mas está vazio):

```text
Traceback (most recent call last):
  File "main.py", line 5, in parse_config
    return int(data)
           ^^^^^^^^^
ValueError: invalid literal for int() with base 10: ''

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "main.py", line 11, in <module>
    config = parse_config('config.txt')
             ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "main.py", line 9, in parse_config
    raise ValueError('Invalid configuration format') from e
ValueError: Invalid configuration format
```

### assert × raise

A declaração `assert` verifica suposições durante a depuração e levanta `AssertionError` quando uma condição é falsa. O Python pode remover assertivas quando executado com `-O`, então elas não devem ser usadas para validação de entrada que precisa sempre ser executada. Use uma condição explícita e `raise` para essas verificações.

```python
def calculate_square_root(number):
    if number < 0:
        raise ValueError('Cannot calculate square root of negative number')
    return number ** 0.5

try:
    result = calculate_square_root(-4)
except ValueError as e:
    print(f'Invalid input: {e}')  # Invalid input: Cannot calculate square root of negative number
```

A instrução `raise` é essencial para criar aplicações robustas onde você precisa aplicar regras de negócio, validar entradas e fornecer mensagens de erro significativas. Ao usar estrategicamente `raise`, você pode tornar seu código mais previsível e mais fácil de depurar, enquanto fornece aos usuários um feedback claro sobre o que deu errado.
