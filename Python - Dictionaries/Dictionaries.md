# Python — Dicionários

> Anotações práticas sobre dicionários (sintaxe, criação com `{}` e `dict()`, iteração com `.values()`, `.keys()`, `.items()` e `enumerate()`), sets (criação, `.add()`, `.remove()`, `.discard()`, `.clear()`, comparações e operadores de conjunto) e expressões regulares com o módulo `re` (sequências especiais, raw strings, quantificadores, flags e as funções `search`, `match`, `fullmatch`, `findall` e `sub`).

---

## Dicionários

Em Python, dicionários são estruturas de dados embutidas que armazenam coleções de pares chave-valor. Eles funcionam de forma muito semelhante aos dicionários reais, onde você procura uma palavra para encontrar seu significado correspondente.

Com dicionários Python, você usa uma chave para encontrar seu valor correspondente. Você deve usar dicionários quando precisar associar valores a chaves únicas. Isso é útil quando você precisa encontrar um valor rapidamente com base na chave e quando precisa representar dados estruturados.

### A sintaxe do dicionário

Esta é a sintaxe geral de um dicionário Python:

```python
dictionary = {
    key1: value1,
    key2: value2
}
```

Primeiro, encontramos a variável que contém o dicionário. Você não precisa necessariamente atribuir o dicionário a uma variável, mas é muito comum fazer isso para mantê-lo na memória e usá-lo depois no código.

Então isso é seguido por chaves (`{}`). E dentro das chaves, existem pares chave-valor.

Cada chave está associada a um valor, então você pode usar a chave para acessar esse valor. Após cada valor, exceto o último, há uma vírgula para separar os diferentes pares chave-valor. Cada chave deve ser única dentro do dicionário. Strings são comumente usadas como chaves. Outros exemplos de chaves válidas incluem números e tuplas de strings e números. No entanto, os valores podem se repetir e podem ser de qualquer tipo de dado.

> A vírgula depois do último par é opcional: o Python aceita as duas formas. O dicionário `products`, mais abaixo, usa essa vírgula final.

### Criando um dicionário

Aqui temos um exemplo de um dicionário que armazena informações sobre uma receita de pizza Margherita:

```python
pizza = {
    'name': 'Margherita Pizza',
    'price': 8.9,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil']
}
```

O dicionário é atribuído à variável `pizza`. Ele tem quatro pares chave-valor: `name`, `price`, `calories_per_slice` e `toppings`.

Outra alternativa seria usar o construtor `dict()`, que cria o dicionário a partir de uma sequência de pares chave-valor.

Esta seria a sintaxe equivalente para o nosso exemplo de pizza. Passamos uma lista de tuplas como argumento para o construtor `dict()`. Estas tuplas contêm a chave como o primeiro elemento e o valor como o segundo elemento.

```python
pizza = dict([('name', 'Margherita Pizza'), ('price', 8.9), ('calories_per_slice', 250), ('toppings', ['mozzarella', 'basil'])])
```

---

## Iterando sobre um dicionário

Você pode iterar sobre um dicionário se precisar acessar e processar seus pares chave-valor. Isso é útil para atualizar seus valores ou aplicar alguma lógica a eles.

Vamos dar uma olhada em algumas das técnicas que você pode usar.

Digamos que temos um dicionário `products` que associa cada produto ao seu preço:

```python
products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}
```

Se quisermos oferecer um desconto de 20% em todos os nossos produtos, podemos percorrer todos os pares chave-valor e modificar os preços.

Os métodos `.values()`, `.keys()` e `.items()` são essenciais para essas técnicas. Nós os abordamos brevemente em uma lição anterior.

Eles retornam um objeto view com os valores, chaves e pares chave-valor do dicionário. Você pode usar esses objetos de visualização em loops `for` para iterar sobre os elementos.

### Iterando sobre valores

Por exemplo, você pode iterar sobre todos os valores do dicionário assim.

Você escreve `for`, a variável do loop (`price` neste caso), `in`, `products.values()` para obter todos os valores do dicionário `products`, dois pontos, e então o corpo do loop, onde pode aplicar qualquer lógica aos valores. Neste caso, estamos imprimindo-os.

A variável do loop assumirá cada um dos valores, um por iteração:

```python
for price in products.values():
    print(price)
```

E aqui está a saída. Como você pode ver, cada valor é impresso no console, um por um:

```text
990
600
250
70
```

### Iterando sobre chaves

Isso funciona exatamente da mesma forma para `.keys()` se você precisar iterar sobre as chaves de um dicionário. Você só precisa iterar sobre `products.keys()` ou `products` diretamente e atribuir um nome descritivo para a variável do loop:

```python
for product in products.keys():
    print(product)

# Ou

for product in products:
    print(product)
```

Esta é a saída. Cada chave é impressa no console, uma de cada vez:

```text
Laptop
Smartphone
Tablet
Headphones
```

### Iterando sobre pares chave-valor

E isso funciona exatamente da mesma forma para pares chave-valor se você precisar iterar sobre as chaves e seus valores correspondentes simultaneamente. Você só precisa iterar sobre `products.items()`:

```python
for product in products.items():
    print(product)
```

Esta é a saída. Agora você obtém tuplas individuais com as chaves e seus valores correspondentes:

```text
('Laptop', 990)
('Smartphone', 600)
('Tablet', 250)
('Headphones', 70)
```

Se você quiser armazenar a chave e o valor em variáveis de loop separadas, basta defini-las e separá-las com uma vírgula. Então, você pode usá-los no corpo do loop.

Aqui, estamos definindo uma variável de loop `product` e uma variável de loop `price`. Cada um conterá seu valor correspondente. É importante defini-los em ordem – a chave primeiro e depois o valor:

```python
for product, price in products.items():
    print(product, price)
```

Esta é a saída. Estamos imprimindo-os lado a lado, mas você pode usar esses valores conforme precisar no seu código.

```text
Laptop 990
Smartphone 600
Tablet 250
Headphones 70
```

### Aplicando mudanças a cada valor em um par chave-valor

Agora que você sabe mais sobre isso, podemos voltar ao nosso exemplo inicial. Se quisermos oferecer um desconto de 20%, multiplicaríamos cada preço por `0.8` e o reatribuiríamos como o valor daquela chave do produto.

Também poderíamos arredondar o resultado para o inteiro mais próximo se quisermos trabalhar com inteiros:

```python
products = {
    'Laptop': 990,
    'Smartphone': 600,
    'Tablet': 250,
    'Headphones': 70,
}

for product, price in products.items():
    products[product] = round(price * 0.8)

print(products)
```

Então, se imprimirmos o dicionário, obteremos esses pares chave-valor com os preços com desconto:

```python
{
    'Laptop': 792,
    'Smartphone': 480,
    'Tablet': 200,
    'Headphones': 56
}
```

### Usando `enumerate()` para acompanhar um contador

E finalmente, se você precisar iterar sobre os pares chave-valor enquanto mantém o controle de um contador, você pode chamar a função `enumerate()`. Este contador atua essencialmente como uma espécie de "índice" ou "contagem" para esse elemento dentro do loop.

A função retorna um objeto `enumerate`, que atribui um inteiro a cada par chave-valor, como um contador. Você pode iniciar o contador a partir de qualquer número, mas por padrão, ele começa em 0.

Aqui, estamos iterando sobre as chaves do dicionário `products`:

```python
for product in enumerate(products):
    print(product)
```

Mas a função `enumerate()` também atribui um inteiro a cada chave, então obtemos tuplas com o inteiro e a chave.

Aqui está a saída:

```text
(0, 'Laptop')
(1, 'Smartphone')
(2, 'Tablet')
(3, 'Headphones')
```

Se precisar, você pode atribuir esses valores a variáveis de loop separadas. Aqui, temos duas variáveis de loop (`index` e `product`). Isto é o que você verá e usará comumente quando trabalhar com `enumerate()`:

```python
for index, product in enumerate(products):
    print(index, product)
```

### Usando `enumerate()` com valores e itens

Se você precisar iterar sobre os valores, pode substituir `products` por `products.values()`:

```python
for price in enumerate(products.values()):
    print(price)
```

A saída terá o índice e o preço em cada tupla:

```text
(0, 990)
(1, 600)
(2, 250)
(3, 70)
```

Você também pode atribuí-los a variáveis de loop separadas:

```python
for index, price in enumerate(products.values()):
    print(index, price)
```

Esta será a saída. Você pode usá-los conforme precisar no seu código:

```text
0 990
1 600
2 250
3 70
```

E com `products.items()`, você pode obter o par chave-valor inteiro além do "index" ou "counter":

```python
for index, product in enumerate(products.items()):
    print(index, product)
```

Neste exemplo, obtemos o índice seguido por uma tupla que contém a chave e o valor do par chave-valor correspondente:

```text
0 ('Laptop', 990)
1 ('Smartphone', 600)
2 ('Tablet', 250)
3 ('Headphones', 70)
```

### Personalizando a contagem inicial

Para personalizar o valor inicial da contagem, você pode passar um segundo argumento para `enumerate()`. Por exemplo, aqui estamos começando a contagem a partir de 1:

```python
for index, product in enumerate(products.items(), 1):
    print(index, product)
```

Você pode ver essa mudança na saída. Agora o primeiro inteiro é 1 em vez de 0:

```text
1 ('Laptop', 990)
2 ('Smartphone', 600)
3 ('Tablet', 250)
4 ('Headphones', 70)
```

Isso funciona com qualquer variação que vimos até agora. Você só precisa passar o número inicial como o segundo argumento.

---

## Sets (conjuntos)

### O que são conjuntos

Conjuntos são uma das estruturas de dados internas do Python. Uma das características principais dos conjuntos é que eles não armazenam valores duplicados. Se você tentar adicionar um valor duplicado a um conjunto, apenas um deles será armazenado.

Conjuntos são mutáveis e não ordenados, o que significa que seus elementos não são armazenados em uma ordem específica, então você não pode usar índices ou chaves para acessá-los. Conjuntos podem conter números, strings e tuplas de números e strings. Uma tupla que contém uma lista não pode ser um elemento de conjunto, mesmo que a própria tupla seja imutável. E eles suportam operações matemáticas de conjuntos, incluindo união, interseção, diferença e diferença simétrica.

### Criando um conjunto

Para definir um conjunto, você só precisa escrever seus elementos dentro de chaves e separá-los com vírgulas. Este é um exemplo de um conjunto de números:

```python
my_set = {1, 2, 3, 4, 5}
```

Uma peculiaridade de trabalhar com conjuntos é que, se você precisar definir um conjunto vazio, deve usar a função `set()`. Se você apenas escrever chaves vazias, como `{}`, o Python criará automaticamente um dicionário.

```python
set() # Conjunto
{}    # Dicionário
```

### Adicionando elementos a um conjunto

Você pode adicionar um elemento a um conjunto com o método `.add()`, e passar o novo elemento como argumento:

```python
my_set.add(6)
```

No nosso exemplo, o novo conjunto seria:

```python
{1, 2, 3, 4, 5, 6}
```

Se você tentar adicionar um elemento que já está no conjunto, apenas um será mantido. Neste caso, já temos o número 5 no conjunto:

```python
my_set.add(5)
```

Então o conjunto não vai mudar:

```python
{1, 2, 3, 4, 5, 6}
```

### Removendo elementos de um conjunto

Para remover um elemento do conjunto, você tem duas opções. Você pode usar o método `.remove()` ou o método `.discard()`, e passar o elemento que deseja remover como argumento.

O método `.remove()` lançará um `KeyError` se o elemento não for encontrado, enquanto o método `.discard()` não lançará:

```python
my_set.remove(4)
my_set.discard(4)
```

O método `.clear()` remove todos os elementos do conjunto:

```python
my_set.clear()
```

### Comparando conjuntos

Conjuntos Python também possuem métodos poderosos que realizam operações matemáticas comuns de conjuntos.

Os métodos `.issubset()` e `.issuperset()` verificam se um conjunto é um subconjunto ou superconjunto de outro conjunto, respectivamente.

Aqui, estamos verificando se `your_set` é um subconjunto de `my_set`, o que é `False` porque nem todos os elementos de `your_set` estão em `my_set`.

Também estamos verificando se `my_set` é um superconjunto de `your_set`. Isto também é `False` porque `my_set` não possui todos os elementos de `your_set`:

```python
my_set = {1, 2, 3, 4, 5}
your_set = {2, 3, 4, 6}

print(your_set.issubset(my_set))   # False
print(my_set.issuperset(your_set)) # False
```

O método `.isdisjoint()` verifica se dois conjuntos são disjuntos, o que significa que eles não têm nenhum elemento em comum. Neste caso, isso é `False` porque `my_set` e `your_set` têm elementos em comum – 2, 3 e 4:

```python
print(my_set.isdisjoint(your_set)) # False
```

### Usando operadores de conjunto

O operador de união `|` retorna um novo conjunto com todos os elementos de ambos os conjuntos:

```python
my_set | your_set # {1, 2, 3, 4, 5, 6}
```

O operador de interseção `&` retorna um novo conjunto com apenas os elementos que os conjuntos têm em comum:

```python
my_set & your_set # {2, 3, 4}
```

O operador de diferença `-` retorna um novo conjunto com os elementos do primeiro conjunto que não estão nos outros conjuntos. Neste exemplo, os números 1 e 5 estão em `my_set` mas NÃO em `your_set`:

```python
my_set - your_set # {1, 5}
```

O operador de diferença simétrica `^` retorna um novo conjunto com os elementos que estão no primeiro ou no segundo conjunto, mas não em ambos. Neste caso, 1 e 5 estão em `my_set` mas não em `your_set`, então eles são incluídos. E o número 6 está em `your_set` mas não em `my_set`, então ele também é incluído:

```python
my_set ^ your_set # {1, 5, 6}
```

Cada um desses operadores também possui seu operador de atribuição composto correspondente se você adicionar o sinal de igual ao lado dele. Esses operadores atribuem automaticamente o conjunto resultante ao primeiro conjunto na expressão:

```text
|=  &=  -=  ^=
```

Por exemplo, o operador `-=` encontra a diferença entre os conjuntos e atualiza o primeiro conjunto com esse resultado:

```python
my_set -= your_set
```

Depois disso, `my_set` será atualizado para `{1, 5}`:

```python
print(my_set) # {1, 5}
```

### Verificando se um elemento está em um conjunto

Você pode verificar se um elemento está em um conjunto ou não com o operador `in`. Aqui, estamos verificando se 5 está em `my_set`. O resultado será um valor booleano `True` ou `False`:

```python
print(5 in my_set)
```

E esses são os fundamentos dos conjuntos. Eles são muito úteis quando você não precisa armazenar os valores em uma ordem específica e quando você só precisa armazenar valores únicos.

---

## Expressões regulares

Uma expressão regular, ou regex, é um padrão usado para buscar uma sequência de caracteres em texto.

Você já usou o operador `in` para verificar se uma string contém uma substring exata. Mas há casos em que você não sabe o texto exato que está procurando, apenas sua forma. Por exemplo, pode querer verificar se uma string começa com algumas letras seguidas de alguns dígitos, ou se um nome de usuário é formado apenas por caracteres permitidos.

Expressões regulares permitem descrever padrões assim e verificar se uma string corresponde a eles. Elas são comumente usadas para validar entrada, buscar em textos e extrair informações de strings.

### O módulo `re` e padrões literais

Em Python, para usar expressões regulares você precisa importar o módulo `re`, que faz parte da biblioteca padrão:

```python
import re
```

O padrão regex mais simples é um padrão literal: uma sequência de caracteres que deve aparecer exatamente como escrita. Por exemplo, o padrão `'cat'` corresponde às letras `c`, `a` e `t`, uma após a outra.

### Buscando com `re.search()`

Para buscar um padrão dentro de uma string, você pode usar a função `search` do módulo `re`. Ela recebe o padrão como primeiro argumento e a string para buscar como segundo argumento:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('cat', sentence))
# <re.Match object; span=(4, 7), match='cat'>
```

Quando `re.search` encontra o padrão em qualquer lugar da string, retorna um objeto de correspondência. O objeto impresso mostra duas coisas:

- `match='cat'` é o texto que correspondeu ao padrão.
- `span=(4, 7)` é a localização da correspondência na string. A correspondência começa no índice `4` e termina logo antes do índice `7`.

Você também pode obter essa informação do objeto de correspondência com seus métodos `group` e `span`:

```python
import re

sentence = 'The cat sat on the mat.'
result = re.search('cat', sentence)

print(result.group()) # cat
print(result.span())  # (4, 7)
```

Quando o padrão não é encontrado, `re.search` retorna `None`:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('dog', sentence)) # None
```

### Maiúsculas, minúsculas e a flag `re.IGNORECASE`

Por padrão, a correspondência de regex é sensível a maiúsculas e minúsculas. Isso significa que o padrão `'Cat'` não corresponde ao texto `cat`:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('Cat', sentence)) # None
```

Para mudar como um padrão é correspondido, você pode passar uma flag como terceiro argumento para `re.search`. A flag `re.IGNORECASE` torna a busca insensível a maiúsculas e minúsculas, então letras maiúsculas e minúsculas são tratadas como iguais:

```python
import re

sentence = 'The cat sat on the mat.'
print(re.search('Cat', sentence, re.IGNORECASE))
# <re.Match object; span=(4, 7), match='cat'>
```

---

## Sequências especiais e quantificadores

### Sequências especiais

Expressões regulares podem conter sequências especiais feitas de uma barra invertida (`\`) seguida por um caractere. Essas sequências têm um significado especial. Aqui estão algumas das mais comuns:

- `\d` corresponde a qualquer dígito decimal, incluindo `0` a `9`.
- `\w` corresponde a qualquer caractere de palavra: letras, dígitos e o sublinhado (`_`).
- `\s` corresponde a qualquer caractere de espaço em branco, como um espaço, uma tabulação ou uma nova linha.
- `\D`, `\W` e `\S` correspondem ao oposto das suas versões em minúsculas. Por exemplo, `\D` corresponde a qualquer caractere que não seja um dígito.

### Raw strings

Mas há um detalhe. Strings em Python também usam barras invertidas para escrever sequências de escape como `\n` (uma nova linha) ou `\t` (uma tabulação):

```python
print('Tab:\tdone') # Tab:    done
```

Isso significa que uma barra invertida em uma string comum do Python pode ser interpretada pelo Python antes mesmo do módulo `re` vê-la. Dependendo do caractere que vem depois, isso pode alterar seu padrão ou fazer o Python exibir um aviso.

Para evitar isso, você pode usar uma raw string. Você cria uma raw string adicionando a letra `r` (ou `R`) antes da aspa de abertura. Raw strings tratam barras invertidas como caracteres literais em vez de sequências de escape:

```python
print(r'Tab:\tdone') # Tab:\tdone
```

Por isso, é uma boa prática sempre escrever padrões regex como raw strings:

```python
import re

room = 'Room 42B'
print(re.search(r'\d', room))
# <re.Match object; span=(5, 6), match='4'>
```

### Quantificadores

Note que `re.search` retorna a primeira correspondência que encontra. Aqui, `\d` corresponde a um único dígito, então a correspondência é apenas `4`. Para corresponder a mais de um dígito, você pode querer usar um quantificador.

Quantificadores especificam quantas vezes o caractere ou sequência anterior pode ser repetido. O quantificador `+` corresponde ao caractere anterior uma ou mais vezes.

Então, enquanto `\d` corresponde a um único dígito, `\d+` corresponde a um ou mais dígitos seguidos:

```python
import re

room = 'Room 42B'
print(re.search(r'\d+', room))
# <re.Match object; span=(5, 7), match='42'>
```

Aqui estão outros quantificadores comuns:

- `*` corresponde ao caractere anterior zero ou mais vezes.
- `?` corresponde ao caractere anterior zero ou uma vez, tornando-o opcional.
- `{n}` corresponde ao caractere anterior exatamente `n` vezes.
- `{n,m}` corresponde ao caractere anterior de `n` a `m` vezes.

```python
import re

print(re.search(r'go*al', 'What a goooal!'))
# <re.Match object; span=(7, 13), match='goooal'>

print(re.search(r'colou?r', 'My favorite color is blue'))
# <re.Match object; span=(12, 17), match='color'>

print(re.search(r'\d{4}', 'Room 42, built in 1987'))
# <re.Match object; span=(18, 22), match='1987'>
```

### Combinando padrões e flags

Você pode combinar caracteres literais, sequências especiais e quantificadores no mesmo padrão. Por exemplo, o padrão `r'\d+ items'` corresponde a um ou mais dígitos, seguido por um espaço e a palavra `items`. Você também pode combiná-lo com a flag `re.IGNORECASE` para que as letras possam ser minúsculas ou maiúsculas:

```python
import re

cart = 'You have 3 ITEMS in your cart.'
print(re.search(r'\d+ items', cart, re.IGNORECASE))
# <re.Match object; span=(9, 16), match='3 ITEMS'>
```

---

## Funções úteis do módulo `re`

Até agora, você usou `re.search` para buscar um padrão em qualquer lugar de uma string. O módulo `re` tem muitas outras funções que trabalham com padrões regex. Nesta lição, você vai aprender sobre algumas das mais úteis.

### `re.match()` — só no início da string

A função `match` funciona como `search`, mas ela só busca o padrão no início da string. Ela retorna um objeto de correspondência se o começo da string corresponder ao padrão, e `None` caso contrário:

```python
import re

print(re.match(r'\d+', '42 apples'))
# <re.Match object; span=(0, 2), match='42'>

print(re.match(r'\d+', 'apples: 42')) # None
```

No segundo exemplo, a string contém dígitos, então `re.search` os encontraria. Mas a string não começa com dígitos, então `re.match` retorna `None`.

### `re.fullmatch()` — a string inteira

O padrão `r'\d+:\d+'` corresponde a um ou mais dígitos, seguidos por dois pontos e um ou mais dígitos. Essa é a forma de um horário como `10:30`.

Imagine que você quer verificar se uma entrada do usuário é um horário, e nada mais. Se você usar `re.search`, vai encontrar um problema:

```python
import re

user_input = '10:30pm'
print(re.search(r'\d+:\d+', user_input))
# <re.Match object; span=(0, 5), match='10:30'>
```

Isso retorna um objeto de correspondência, mesmo que `10:30pm` não siga o formato esperado. Isso acontece porque `re.search` busca o padrão em qualquer lugar da string e ignora quaisquer caracteres extras ao redor da correspondência. `re.match` teria o mesmo problema, porque `10:30pm` começa com um horário válido.

Quando você está validando dados, geralmente quer que a string inteira siga o padrão. Para isso, você pode usar a função `fullmatch`. Ela retorna um objeto de correspondência somente quando o padrão corresponde à string inteira, e `None` caso contrário:

```python
import re

print(re.fullmatch(r'\d+:\d+', '10:30pm')) # None

print(re.fullmatch(r'\d+:\d+', '10:30'))
# <re.Match object; span=(0, 5), match='10:30'>
```

### `re.findall()` — todas as correspondências

`search`, `match` e `fullmatch` retornam no máximo uma correspondência. Quando você quer todas as correspondências em uma string, pode usar a função `findall`. Ela retorna uma lista de strings com todas as correspondências que encontrar:

```python
import re

menu = 'Coffee costs 3 dollars, tea costs 2, and cake costs 5.'
print(re.findall(r'\d+', menu)) # ['3', '2', '5']
```

Se não houver correspondências, `findall` retorna uma lista vazia:

```python
import re

print(re.findall(r'\d+', 'No numbers here')) # []
```

### `re.sub()` — substituindo correspondências

A função `sub` substitui cada correspondência de um padrão por outra string. Ela recebe o padrão, a string de substituição e a string para buscar, e retorna uma nova string:

```python
import re

message = 'My phone number is 555 0123'
print(re.sub(r'\d', '*', message))
# My phone number is *** ****
```

`sub` também tem dois parâmetros opcionais. O primeiro é `count`, que limita quantas correspondências serão substituídas:

```python
import re

message = 'My phone number is 555 0123'
print(re.sub(r'\d', '*', message, count=3))
# My phone number is *** 0123
```

O segundo é `flags`. Como as outras funções, `sub` pode usar flags como `re.IGNORECASE`:

```python
import re

sentence = 'Cat and cat'
print(re.sub('cat', 'dog', sentence, flags=re.IGNORECASE))
# dog and dog
```

Sempre passe `count` e `flags` como argumentos nomeados. Se você passar `re.IGNORECASE` como quarto argumento posicional, o Python vai tratá-lo como o valor de `count` em vez disso.

### Resumo

| Função           | O que busca                                  | Retorna                                |
| ---------------- | -------------------------------------------- | -------------------------------------- |
| `re.search()`    | a primeira correspondência em qualquer lugar | objeto de correspondência ou `None`    |
| `re.match()`     | o padrão só no início da string              | objeto de correspondência ou `None`    |
| `re.fullmatch()` | o padrão na string inteira                   | objeto de correspondência ou `None`    |
| `re.findall()`   | todas as correspondências                    | lista de strings (vazia se não houver) |
| `re.sub()`       | todas as correspondências (ou até `count`)   | nova string com as substituições       |
