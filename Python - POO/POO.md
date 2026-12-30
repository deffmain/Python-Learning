# Python — Programação Orientada a Objetos

> Anotações práticas sobre programação orientada a objetos (POO): classes e objetos, encapsulamento com os prefixos `_` e `__` (name mangling), métodos não públicos e propriedades com `@property` (getters, setters e deleters).

---

## Programação orientada a objetos

A programação orientada a objetos, também conhecida como POO, é um estilo de programação no qual os desenvolvedores tratam tudo em seu código como um objeto do mundo real.

Uma classe é como um modelo para a criação de objetos. Cada objeto criado a partir de uma classe possui atributos que definem dados e métodos que definem os comportamentos dos objetos.

### Criando classes e objetos

Em uma lição anterior, você aprendeu como criar classes. Aqui está um lembrete da sintaxe:

```python
class ClassName:
    def __init__(self, attribute):
        self.attribute = attribute

    def method_name(self):
        pass  # lógica do método
```

Aqui está um exemplo de uma classe que usa o método especial `__init__` para inicializar os atributos de marca e cor sempre que um objeto é criado usando a classe:

```python
class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

# Cria dois objetos a partir da classe Car
car1 = Car('Toyota', 'red')
car2 = Car('Lambo', 'green')

print('Car 1 Brand:', car1.brand)  # Car 1 Brand: Toyota
print('Car 1 Color:', car1.color)  # Car 1 Color: red

print('Car 2 Brand:', car2.brand)  # Car 2 Brand: Lambo
print('Car 2 Color:', car2.color)  # Car 2 Color: green
```

---

## Encapsulamento

A programação orientada a objetos possui quatro princípios fundamentais que ajudam a organizar e gerenciar o código de forma eficaz. São eles: encapsulamento, herança, polimorfismo e abstração.

O restante desta seção se concentrará em como funciona o encapsulamento.

Encapsulamento é o agrupamento dos atributos e métodos de um objeto em uma única unidade, a classe.

Com o encapsulamento, você pode ocultar o estado interno do objeto por trás de um conjunto simples de métodos e atributos públicos que funcionam como portas. Por trás dessas portas, encontram-se atributos e métodos não públicos (destinados ao uso interno) que controlam como os dados são alterados e quem pode vê-los.

### Prefixo de um sublinhado (`_`)

Digamos que você queira monitorar o saldo de uma carteira. Você quer permitir que as pessoas depositem ou retirem dinheiro da carteira, mas ninguém deve poder alterar o saldo diretamente.

Nesse caso, você pode criar os métodos públicos `deposit()` e `withdraw()` e ocultar o saldo no atributo `_balance`:

```python
class Wallet:
    def __init__(self, balance):
        self._balance = balance  # Para uso interno, por convenção

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount  # Adiciona ao saldo com segurança

    def withdraw(self, amount):
        if 0 < amount <= self._balance:
            self._balance -= amount  # Retira do saldo com segurança
```

Por convenção, prefixar atributos e métodos com um único sublinhado significa que eles se destinam ao uso interno. Ninguém deve acessá-los diretamente de fora da classe, pois isso contraria os princípios de encapsulamento, o que pode levar a erros.

### Prefixo de dois sublinhados (`__`)

Embora um único sublinhado como prefixo seja uma convenção que sinaliza que um atributo se destina ao uso interno, prefixar um atributo com dois sublinhados aciona um mecanismo chamado "name mangling" (alteração de nomes). O Python renomeia automaticamente o atributo nos bastidores (por exemplo, `__balance` torna-se `_Wallet__balance`). Isso não é uma medida de segurança rigorosa, mas sim uma proteção para evitar colisões acidentais de nomes, especialmente se a classe for estendida por subclasses posteriormente. Isso dificulta o acesso externo acidental, mas não o impede completamente.

```python
class Wallet:
    def __init__(self, balance):
        self.__balance = balance  # Atributo não público

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount  # Adiciona ao saldo com segurança

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount  # Retira do saldo com segurança

account = Wallet(500)
print(account.__balance)  # AttributeError: 'Wallet' object has no attribute '__balance'
```

Para obter o valor atual de `__balance`, você pode definir um método `get_balance()`. Por exemplo:

```python
class Wallet:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance


acct_one = Wallet(100)
acct_one.deposit(50)
print(acct_one.get_balance())  # 150

acct_two = Wallet(450)
acct_two.withdraw(28)
print(acct_two.get_balance())  # 422

acct_two.deposit(150)
print(acct_two.get_balance())  # 572
```

### Métodos não públicos

Você também pode definir um método não público `__validate()` para verificar se cada depósito ou saque é um número positivo:

```python
class Wallet:
    def __init__(self):
        self.__balance = 0

    def __validate(self, amount):
        if amount <= 0:
            raise ValueError('Amount must be positive')

    def deposit(self, amount):
        self.__validate(amount)
        self.__balance += amount

    def withdraw(self, amount):
        self.__validate(amount)
        if amount > self.__balance:
            raise ValueError('Insufficient funds')
        self.__balance -= amount

    def get_balance(self):
        return self.__balance

acct_one = Wallet()
acct_one.deposit(3)
print(acct_one.get_balance())  # 3

acct_one.deposit(50)
print(acct_one.get_balance())  # 53

acct_one.deposit(-4)   # ValueError: Amount must be positive
acct_one.withdraw(-8)  # ValueError: Amount must be positive
acct_one.withdraw(58)  # ValueError: Insufficient funds
```

> As três últimas linhas mostram o erro de cada chamada isoladamente. Executadas em sequência, o programa para na primeira exceção não tratada.

Como você pode ver, o método `__validate()` não é público e funciona nos bastidores dos métodos públicos `deposit()` e `withdraw()` para garantir que o valor seja sempre válido.

---

## Getters, setters e propriedades

Getters e setters são métodos que permitem controlar como os atributos de uma classe são acessados e modificados. Com getters, você recupera um valor, e com setters, você define um valor.

### Propriedades

Essas ações são realizadas por meio do que é conhecido como propriedades. Elas são o que conectam os métodos getters e setters e permitem o acesso aos dados.

As propriedades funcionam como atributos, mas se comportam como métodos internamente. Pense nelas como dados que você define como métodos, mas que funcionam como atributos. Isso significa que você pode acessar propriedades com a notação de ponto em vez de parênteses ou colchetes.

A principal função das propriedades é executar lógica adicional nos bastidores quando você obtém, define ou exclui valores com elas. Isso as torna a escolha perfeita quando você deseja acessar ou manipular dados dentro de objetos.

Então, por que usar propriedades em vez de métodos? É principalmente uma questão de legibilidade e convenção. Elas tornam seu código mais limpo e fácil de ler.

Ao usar um método, você sempre precisa chamá-lo com parênteses. Mas com uma propriedade, você pode acessá-la como um atributo normal, usando a notação de ponto. Isso faz com que seu código pareça simples, mesmo quando realiza trabalho extra nos bastidores.

Por exemplo, você pode querer calcular um valor ou verificar se um novo valor é válido antes de salvá-lo. Em vez de chamar um método para isso, você pode usar uma abordagem semelhante à de um atributo.

### O decorador `@property`

Em Python, um decorador é um objeto que você pode chamar, como uma função ou classe, que recebe uma função ou classe e retorna uma substituição. Você o aplica colocando `@` seguido pelo nome do decorador (`@decorator`) acima da definição.

Embora seja possível criar decoradores personalizados, isso está além do escopo desta lição. Basta saber que, para criar uma propriedade, você define um método e coloca o decorador `@property` acima dele. Isso transforma o método em uma propriedade, permitindo que ela seja acessada como um atributo enquanto o método decorado é chamado internamente.

### Criando um getter

Isso nos leva aos getters. Veja como criar um com o decorador `@property`:

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):  # Getter para obter o raio
        return self._radius

    @property
    def area(self):  # Getter para calcular a área
        return 3.14 * (self._radius ** 2)

my_circle = Circle(3)

print(my_circle.radius)  # 3
print(my_circle.area)    # 28.26
```

Este exemplo retorna o raio e calcula a área de um círculo.

Observe como usamos `_radius` em vez de `radius` dentro da classe. O sublinhado é uma convenção comum em Python para indicar que um atributo se destina ao uso interno e não deve ser acessado diretamente de fora da classe.

### Criando um setter

Para criar um método setter para definir o raio, por exemplo, você precisa definir outro método com o mesmo nome e usar `@<property_name>.setter` acima dele:

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius  # Chama o setter

    @property
    def radius(self):  # Getter para obter o raio
        return self._radius

    @radius.setter
    def radius(self, value):  # Setter para definir o raio
        if value <= 0:
            raise ValueError('Radius must be positive')
        self._radius = value

my_circle = Circle(3)
print('Initial radius:', my_circle.radius)  # Initial radius: 3

my_circle.radius = 8
print('After modifying the radius:', my_circle.radius)  # After modifying the radius: 8
```

O uso de `self.radius` dentro do `__init__` garante que o método setter seja executado durante a criação do objeto, de modo que valores de raio inválidos sejam detectados imediatamente.

Neste exemplo, o setter do raio não está apenas definindo o raio do círculo; ele também está executando uma validação para garantir que o raio seja positivo.

### Como o Python chama getters e setters

Depois de definir os métodos getters e setters, o Python os chama automaticamente nos bastidores sempre que você usa a sintaxe normal de atributos:

```python
my_circle.radius      # Chama o getter
my_circle.radius = 4  # Chama o setter
```

Observe que, dentro do setter, você não pode atribuir o novo valor usando o nome da propriedade. Isso ocorre porque, com `self.radius = value`, o setter seria chamado novamente de dentro do próprio setter, que o chamaria novamente, e assim por diante, até que o Python o interrompa com um `RecursionError`. Em vez disso, você deve armazenar o valor com um nome diferente. Por convenção, esse nome é o nome da propriedade precedido por um sublinhado, como em `self._radius = value`.

### Criando um deleter

Assim como você pode controlar como um atributo é acessado por meio de um getter e como ele é modificado com um setter, você também pode controlar como ele é excluído usando um deleter.

Um deleter executa uma lógica personalizada quando você usa a instrução `del` em uma propriedade. Para criar um, você usa o decorador `@<property_name>.deleter`:

```python
class Circle:
    def __init__(self, radius):
        self.radius = radius

    # Getter
    @property
    def radius(self):
        return self._radius

    # Setter
    @radius.setter
    def radius(self, value):
        if value <= 0:
            raise ValueError("Radius must be positive")
        self._radius = value

    # Deleter
    @radius.deleter
    def radius(self):
        print("Deleting radius...")
        del self._radius
```

Eis como o deleter pode ser utilizado:

```python
# Cria um objeto círculo com um raio
my_circle = Circle(33)
print("Initial radius:", my_circle.radius)  # Initial radius: 33

# Exclui o raio (chama o deleter)
del my_circle.radius      # Deleting radius...
print("Radius deleted!")  # Radius deleted!

# Tenta acessar o raio depois da exclusão
try:
    print(my_circle.radius)
except AttributeError as e:
    print("Error:", e)  # Error: 'Circle' object has no attribute '_radius'
```
