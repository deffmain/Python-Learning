# Python — Classes e Objetos

> Anotações práticas sobre classes e objetos (criação de classes, `__init__()` e `self`), atributos de instância e de classe, métodos, métodos especiais (`__len__()`, `__str__()`, `__eq__()`, `__getitem__()`, `__contains__()` e `__iter__()`) e manipulação dinâmica de atributos com `getattr()`, `setattr()`, `hasattr()`, `delattr()` e `dir()`.

---

## Classes e objetos

Em Python, classes e objetos trabalham juntos para organizar e gerenciar dados. Você cria uma classe para definir comportamentos compartilhados e depois cria objetos que usam esses comportamentos.

Em outras palavras, uma classe é como um modelo ou template que você usa para criar objetos.

Vamos ver o que são classes e como usá-las para criar objetos.

### Criando uma classe

Para criar uma classe, você usa a palavra-chave `class` seguida do nome da classe e dois pontos. Então, dentro da classe, você pode adicionar um inicializador, junto com quaisquer atributos e métodos.

Atributos são como variáveis dentro de uma classe e são usados para armazenar dados. Métodos são funções definidas dentro de uma classe e são as ações que objetos criados com uma classe podem executar.

Aqui está a sintaxe básica de uma classe:

```python
class ClassName:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sample_method(self):
        print(self.name.upper())
```

- `class ClassName` é composto pela palavra-chave `class` para criar uma classe, seguida pelo nome da classe, aqui chamado de `ClassName`. É comum em Python usar a convenção **PascalCase** ao nomear classes.
- `def __init__(self, name, age)` é o método especial chamado automaticamente quando um novo objeto é criado. Ele inicializa os atributos dos objetos que serão criados com a classe.

  Além disso, o primeiro parâmetro de `__init__` é sempre uma referência ao objeto específico que está sendo criado ou usado. Por convenção, esse parâmetro é chamado de `self`, mas tecnicamente, você pode usar qualquer nome. `self` permite que você acesse os próprios atributos e métodos do objeto.
- `self.name = name` e `self.age = age` são os atributos que os objetos terão.
- `def sample_method(self):` é o método que cada objeto criado pode chamar.
- `print(self.name.upper())` é o que o método `sample_method` fará, neste caso, ele imprime o nome em maiúsculas.

### Um exemplo de classe `Dog`

Se isso tudo parecer demais, não se preocupe. Vamos dar uma olhada em um exemplo semelhante da classe `Dog` e como você pode criar objetos a partir dela:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name.upper()} says woof woof!")
```

### Criando objetos a partir de uma classe

Com esta classe `Dog`, você pode criar um objeto. Aqui está a sintaxe básica para criar objetos a partir de uma classe:

```python
object_1 = ClassName(attribute_1, attribute_2)
object_2 = ClassName(attribute_1, attribute_2)
```

Você também pode chamar qualquer um dos métodos definidos na classe a partir de cada objeto:

```python
object_1.method_name()
object_2.method_name()
```

Agora vamos criar dois cachorros usando a classe `Dog` como modelo:

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name.upper()} says woof woof! I'm {self.age} years old!")

dog_1 = Dog("Jack", 3)
dog_2 = Dog("Thatcher", 5)

# Chama o método bark
dog_1.bark()  # JACK says woof woof! I'm 3 years old!
dog_2.bark()  # THATCHER says woof woof! I'm 5 years old!
```

Como você pode ver, criamos dois objetos dog usando a classe `Dog`. Ao inicializar `dog_1`, a string `Jack` e o número `3` são passados, o que define os atributos `name` e `age` para essa instância. E `dog_2` é inicializado com a string `Thatcher` e o número `5` como seu `name` e `age`, respectivamente.

Então, quando você chamar o método `.bark()` em `dog_1` e `dog_2`, poderá ver como as duas saídas diferem, porque cada uma usa os atributos únicos `name` e `age` que você passou ao criar cada objeto.

### Diferenças entre classes e objetos

Em resumo, a diferença entre uma classe e um objeto é que uma classe é o modelo ou o projeto e um objeto é o que é criado usando esse modelo.

Além disso, uma classe define quais dados e comportamentos o objeto deve ter e um objeto contém os dados reais e usa esse comportamento. Você escreve uma classe uma vez e pode criar muitos objetos a partir dela, cada um com dados diferentes.

---

## Atributos e métodos

Na última lição, você aprendeu sobre classes e como elas funcionam como modelos para criar objetos.

Aqui, vamos nos aprofundar em atributos e métodos.

Vamos dar uma olhada mais de perto nos atributos primeiro e depois nos métodos.

### Atributos de instância e de classe

Atributos são variáveis que pertencem a um objeto, então eles armazenam dados. Existem dois tipos de atributos: atributos de instância e atributos de classe.

Os atributos de instância são únicos para cada objeto criado a partir de uma classe e você geralmente os define com o método `__init__`. Os atributos de classe, por outro lado, pertencem à própria classe e são compartilhados por todas as instâncias dessa classe.

Para acessar um atributo, você usa a notação de ponto.

Aqui estão exemplos de atributos de instância e de classe e como acessá-los a partir de objetos:

```python
class Dog:
    species = "French Bulldog"  # Atributo de classe

    def __init__(self, name):
        self.name = name  # Atributo de instância

print(Dog.species)  # French Bulldog

dog1 = Dog("Jack")
print(dog1.name)     # Jack
print(dog1.species)  # French Bulldog

dog2 = Dog("Tom")
print(dog2.name)     # Tom
print(dog2.species)  # French Bulldog
```

Observe que você pode acessar atributos da classe diretamente pela própria classe, mas atributos de instância devem ser acessados por meio de uma instância da classe. No exemplo acima, o inicializador exige que dados sejam passados ao criar cada objeto para definir seus atributos.

Carros são outro bom exemplo, já que todos os carros têm um modelo e cor:

```python
class Car:
    def __init__(self, color, model):
        self.color = color
        self.model = model

car_1 = Car("red", "Toyota Corolla")
car_2 = Car("green", "Lamborghini Revuelto")

print(car_1.model)  # Toyota Corolla
print(car_2.model)  # Lamborghini Revuelto

print(car_1.color)  # red
print(car_2.color)  # green
```

### Métodos

Métodos são funções definidas dentro de uma classe. Com eles, qualquer objeto definido a partir de uma classe pode executar ações que operam ou modificam seus próprios dados. Você também acessa um método com notação de ponto.

Por exemplo, cães podem latir. Então podemos ter um método `bark` na classe `Dog` como você viu em uma lição anterior:

```python
class Dog:
    species = "French Bulldog"

    def __init__(self, name):
        self.name = name

    def bark(self):
        return f"{self.name} says woof woof!"

jack = Dog("Jack")
jill = Dog("Jill")

print(jack.bark())  # Jack says woof woof!
print(jill.bark())  # Jill says woof woof!
```

Uma classe `Car` também pode ter um método `describe`:

```python
class Car:
    def __init__(self, color, model):
        self.color = color  # Atributo de instância
        self.model = model  # Atributo de instância

    def describe(self):
        return f"This car is a {self.color} {self.model}"

car_1 = Car("red", "Toyota Corolla")
car_2 = Car("green", "Lamborghini Revuelto")

print(car_1.describe())  # This car is a red Toyota Corolla
print(car_2.describe())  # This car is a green Lamborghini Revuelto
```

---

## Métodos especiais

Métodos especiais em Python, também conhecidos como "métodos mágicos" ou "métodos dunder", são métodos especiais do Python que começam e terminam com dois underscores (`__`). A palavra "dunder" vem justamente de double underscores (**d** de double, **under** de underscores).

Você provavelmente já usou métodos especiais sem saber. Toda vez que você escreve algo como `3 + 4`, o Python silenciosamente executa `(3).__add__(4)` por trás dos panos. Esse é um método especial em ação. Então, embora você _possa_ chamar métodos especiais diretamente, raramente faz isso. Algo como `3 + 4` é muito mais claro e fácil de ler do que chamar `(3).__add__(4)` você mesmo.

Além de `__add__`, `__init__()` é outro método especial que você verá e usará mais, pois é um inicializador de classe. Existem também outros como `__len__()` e `__str__()`.

Pense nos métodos especiais como os diretores das atividades entre uma pessoa programando e o próprio interpretador da linguagem Python.

### Quando o Python chama métodos especiais

Lembre-se, você não precisa chamar métodos especiais diretamente. Em vez disso, o Python os chama automaticamente quando certas ações acontecem. Essas operações incluem:

- **Operações aritméticas como adição, subtração, multiplicação, divisão e outras**. Para adição, `__add__()` é chamado, `__sub__()` para subtração, `__mul__()` para multiplicação e `__truediv__()` para divisão.
- **Operações de string como concatenação, repetição, formatação e conversão para texto**. `__add__()` é chamado para concatenação, `__mul__()` para repetição, `__format__()` para formatação, `__str__()` e `__repr__()` para conversão para texto e assim por diante.
- **Operações de comparação como igualdade, menor que, maior que e outras**. `__eq__()` é chamado para verificações de igualdade, `__lt__()` para menor que, `__gt__()` para maior que e assim por diante.
- **Operações de iteração como tornar um objeto iterável e avançar pelos itens**. `__iter__()` é chamado para retornar um iterador e `__next__()` para buscar o próximo item.

### Por que classes personalizadas precisam de métodos especiais

Normalmente, os tipos de dados do Python como strings e números já sabem como somar coisas, fazer concatenação, comparar igualdade, ser usados em loops e outros.

Quando você cria sua própria classe, algumas operações, como imprimir e comparações de igualdade, têm comportamento padrão. Outras operações, como chamar `len()`, exigem que você implemente o método especial correspondente.

É aí que os métodos especiais entram: eles permitem que você personalize o comportamento embutido do Python.

Digamos que você queira obter o número de páginas em objetos book criados com a classe abaixo, ou compará-los e obter uma string legível dos objetos. Aqui está o que acontece sem métodos especiais:

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

book1 = Book("Built Wealth Like a Boss", 420)
book2 = Book("Be Your Own Start", 420)

try:
    print(len(book1))
except TypeError:
    print("TypeError: object of type 'Book' has no len()")
print(str(book1))      # <__main__.Book object at 0x102ed2900>
print(book1 == book2)  # False, mesmo os dois tendo o mesmo número de páginas
```

No exemplo:

- `len(book1)` gera um `TypeError` porque o Python não sabe como obter o comprimento do seu objeto book sem o `__len__()`. Tratar a exceção permite que o restante do código seja executado.
- `str(book1)` imprimiu algo como `<__main__.Book object at 0x102ed2900>` porque essa é a representação padrão quando você não usa `__str__()`.
- `book1 == book2` resultou em `False` porque o Python apenas verifica se ambos os objetos são os mesmos na memória, não pelo conteúdo.

### Definindo seus próprios métodos especiais

Aqui está como você pode definir seus próprios métodos especiais `__len__()`, `__str__()` e `__eq__()` para facilitar o trabalho com objetos criados a partir da classe `Book`:

```python
class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __len__(self):
        return self.pages

    def __str__(self):
        return f"'{self.title}' has {self.pages} pages"

    def __eq__(self, other):
        return self.pages == other.pages

book1 = Book("Built Wealth Like a Boss", 420)
book2 = Book("Be Your Own Start", 420)

print(len(book1))      # 420
print(len(book2))      # 420
print(str(book1))      # 'Built Wealth Like a Boss' has 420 pages
print(str(book2))      # 'Be Your Own Start' has 420 pages
print(book1 == book2)  # True
print(book1 is book2)  # False
```

O método personalizado `__eq__()` faz com que `book1 == book2` retorne `True` porque ambos os livros têm o mesmo número de páginas. As duas instâncias de `Book` ainda são objetos distintos, então `book1 is book2` retorna `False`. Definir `__eq__()` muda a forma como a igualdade é verificada; não altera a identidade do objeto.

### Um exemplo de carrinho de compras

Outro exemplo é um carrinho de compras onde você faz o seguinte:

- Adicione itens ao carrinho
- Remova itens do carrinho
- Obtenha o número de itens no carrinho
- Verifique quais itens estão no carrinho
- Verifique se um item específico está no carrinho
- Retorne ou exiba um item em um índice específico no carrinho

Embora você possa ter um método que adiciona itens ao carrinho e remove certos itens do carrinho, você pode criar métodos especiais para toda a outra funcionalidade:

- `__len__()` para obter o comprimento dos itens no carrinho
- `__iter__()` para percorrer os itens no carrinho para que você possa vê-los
- `__contains__()` para verificar se um item específico está no carrinho
- `__getitem__()` para retornar ou exibir um item em um índice específico no carrinho

Aqui está um exemplo de uma classe `Cart` com esses métodos definidos pelo usuário e métodos especiais:

```python
class Cart:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def remove(self, item):
        if item in self.items:
            self.items.remove(item)
        else:
            print(f'{item} is not in cart')

    def list_items(self):
        return self.items

    def __len__(self):
        return len(self.items)

    def __getitem__(self, index):
        return self.items[index]

    def __contains__(self, item):
        return item in self.items

    def __iter__(self):
        return iter(self.items)
```

E aqui está como você pode usá-los:

```python
cart = Cart()
cart.add('Laptop')
cart.add('Wireless mouse')
cart.add('Ergo keyboard')
cart.add('Monitor')

for item in cart:
    print(item, end=' ')  # Laptop Wireless mouse Ergo keyboard Monitor

print(len(cart))  # 4
print(cart[3])    # Monitor

print('Monitor' in cart)  # True
print('banana' in cart)   # False

cart.remove('Ergo keyboard')

print(cart.list_items())  # ['Laptop', 'Wireless mouse', 'Monitor']

cart.remove('banana')  # banana is not in cart
```

> Repare: como o `print()` dentro do loop usa `end=' '`, nenhuma quebra de linha é impressa no fim do loop. Por isso o `4` do `len(cart)` aparece na mesma linha dos itens: `Laptop Wireless mouse Ergo keyboard Monitor 4`.

---

## Manipulando atributos dinamicamente

Em uma lição anterior, você aprendeu sobre atributos sendo as variáveis que pertencem a um objeto. Isso significa que eles armazenam dados que descrevem o estado ou o comportamento do objeto.

Por exemplo, um carro normalmente teria uma marca e um modelo. A marca e o modelo poderiam ser atributos para uma classe `Car`:

```python
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

my_car = Car('Lamborghini', 'Gallardo')
print(my_car.brand)  # Lamborghini
print(my_car.model)  # Gallardo
```

Mas às vezes, você pode não saber quais atributos precisa até que seu programa esteja em execução. Imagine que você está escrevendo um script que recebe nomes de atributos de um usuário ou de um arquivo de configuração. Esses não são atributos que você pode codificar antecipadamente.

É aí que entra o manuseio dinâmico de atributos. Dessa forma, você pode acessar, modificar, verificar ou até mesmo excluir atributos usando seus nomes como variáveis e não como nomes fixos no seu código. Isso dá ao seu programa a flexibilidade para responder a diferentes dados ou entradas do usuário em tempo real.

Python oferece quatro funções internas práticas para trabalhar dinamicamente com atributos de objetos. Elas são `getattr()`, `setattr()`, `hasattr()` e `delattr()`.

Elas permitem que você acesse, crie, verifique e remova atributos usando nomes de variáveis. Vamos dar uma olhada em cada uma em ação.

### `getattr()`

`getattr()` possibilita ler um atributo de um objeto quando você não sabe seu nome até o tempo de execução. Se o atributo não existir, ele gera um `AttributeError`, a menos que você forneça um valor padrão.

Para usá-lo, você passa o objeto, o nome do atributo e um valor padrão opcional:

```python
getattr(object, attribute_name, default_value)
```

Aqui está um exemplo:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person('John Doe', 30)

print(getattr(person, 'name'))            # John Doe
print(getattr(person, 'age'))             # 30
print(getattr(person, 'city', 'Milano'))  # Milano
```

No exemplo acima, `Milano` é um valor padrão porque `city` não existe na classe `Person`.

Como dissemos anteriormente, o verdadeiro poder de `getattr()` fica evidente quando o nome do atributo vem de uma variável, como de uma entrada do usuário ou de algum arquivo.

Nesse caso, você não pode usar a sintaxe regular `object.attribute_name` porque o nome do atributo não é fixo.

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person('John Doe', 30)

attr_name = input('Enter the attribute you want to see: ')
print(getattr(person, attr_name, 'Attribute not found'))
```

Neste caso, se o usuário digitar `name`, ele verá `John Doe` e se digitar `age`, ele verá `30`. E se digitar algo que não existe na classe como `email`, ele verá `Attribute not found`.

É exatamente aqui que o manuseio dinâmico de atributos se destaca. Ele permite que seu código responda a entradas e dados que ele não viu antes.

### Listando atributos com `dir()`

Além disso, você pode querer examinar os atributos que um objeto possui, não apenas os que você já conhece. A função embutida `dir()` permite inspecionar os atributos disponíveis em um objeto. Ela retorna uma lista com os nomes válidos dos atributos do objeto. Veja como usá-la:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

person = Person('John Doe', 30)

# Percorre todos os atributos do objeto person com a função dir()
for attr in dir(person):
    # Ignora métodos dunder como __init__ ou __str__ e os métodos comuns
    if not attr.startswith('__') and not callable(getattr(person, attr)):
        value = getattr(person, attr)
        print(f'{attr}: {value}')

# Saída:
# age: 30
# name: John Doe
```

No loop acima, `callable()` é uma função embutida que retorna `True` se o objeto passado a ela puder ser chamado como uma função ou método, e `False` caso contrário. Ao verificar `not callable(getattr(person, attr))`, o loop ignora os métodos e imprime apenas os atributos de dados como `name` e `age`.

### `setattr()`

A função `setattr()` permite que você crie um novo atributo ou atualize um existente dinamicamente. A sintaxe é a seguinte:

```python
setattr(object, attribute_name, value)
```

Aqui está um exemplo que define atributos de configuração com base em dados vindos de um arquivo de configuração ou de variáveis de ambiente:

```python
class Configuration:
    pass

# Dados carregados em tempo de execução (como de um arquivo de configuração ou .env)
settings_data = {
    'server_url': 'https://api.example.com',
    'timeout_sec': 30,
    'max_retries': 5
}

config_obj = Configuration()

# Define os atributos dinamicamente usando as chaves e os valores do dicionário
for attr_name, attr_value in settings_data.items():
    setattr(config_obj, attr_name, attr_value)

print(config_obj.server_url)   # https://api.example.com
print(config_obj.timeout_sec)  # 30
```

### `hasattr()`

Também existe `hasattr()`. Antes de fazer algo com um atributo ou excluí-lo, é uma boa prática verificar se ele existe. É isso que `hasattr()` permite fazer. Ele verifica se um atributo existe e retorna `True` ou `False` com base no resultado.

Aqui está a sintaxe básica:

```python
hasattr(object, attribute_name)
```

E aqui está um exemplo que verifica dinamicamente a existência de atributos em uma instância da classe `Product`:

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

product_a = Product('T-Shirt', 25)

required_attributes = ['name', 'price', 'inventory_id']

for attr in required_attributes:
    if not hasattr(product_a, attr):
        print(f"ERROR: Product is missing the required attribute: '{attr}'")
    else:
        # Acessa os atributos dinamicamente depois de confirmar que eles existem
        print(f'{attr}: {getattr(product_a, attr)}')

# Saída:
# name: T-Shirt
# price: 25
# ERROR: Product is missing the required attribute: 'inventory_id'
```

A saída `ERROR` ocorreu porque `inventory_id` está ausente na classe `Product` e em sua instância.

### `delattr()`

Por fim, `delattr()` permite que você remova um atributo dinamicamente:

```python
delattr(object, attribute_name)
```

Por exemplo, imagine que um objeto foi totalmente processado, então você decide limpar quaisquer atributos sensíveis ou temporários que possam existir antes de salvar a versão final. Depois disso, você pode usar `dir()` para percorrer os atributos restantes:

```python
class UserSession:
    def __init__(self, user_id, token):
        self.user_id = user_id
        self.auth_token = token  # sensível
        self.temp_counter = 0    # temporário

session = UserSession(101, 'a1b2c3d4e5')

# Lista de atributos a remover dinamicamente antes de "salvar" a sessão
attributes_to_clean = ['auth_token', 'temp_counter']

# Remove dinamicamente os atributos indicados
for attr in attributes_to_clean:
    if hasattr(session, attr):
        delattr(session, attr)
        print(f'Removed attribute: {attr}')

print('\nFinal attributes remaining:')

# Percorre os atributos restantes com dir()
for attr in dir(session):
    # Ignora métodos dunder como __init__ ou __str__ e os métodos comuns
    if not attr.startswith('__') and not callable(getattr(session, attr)):
        print(f' - {attr}: {getattr(session, attr)}')

# Saída:
# Removed attribute: auth_token
# Removed attribute: temp_counter
#
# Final attributes remaining:
#  - user_id: 101
```

E é assim que você pode manipular atributos dinamicamente!

### Resumo

| Função                              | O que faz                                                                 |
| ----------------------------------- | ------------------------------------------------------------------------- |
| `getattr(obj, nome, padrão)`        | lê um atributo; sem `padrão`, lança `AttributeError` se ele não existir   |
| `setattr(obj, nome, valor)`         | cria um atributo novo ou atualiza um existente                            |
| `hasattr(obj, nome)`                | retorna `True` se o atributo existe e `False` caso contrário              |
| `delattr(obj, nome)`                | remove um atributo                                                        |
| `dir(obj)`                          | retorna a lista com os nomes dos atributos e métodos do objeto            |
