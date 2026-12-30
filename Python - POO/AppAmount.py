"""
Arquivo: AppAmount.py
Tema: Aplicativo de orçamento com a classe Category e gráfico de gastos em texto

Métodos praticados:
- Category.__init__()    → guarda o nome da categoria e cria o ledger, a lista de transações
- Category.deposit()     → acrescenta ao ledger um dicionário com amount e description
- Category.withdraw()    → registra a retirada como valor negativo, se houver saldo, e
                           retorna True ou False
- Category.get_balance() → soma o amount de cada transação do ledger num loop for
- Category.transfer()    → retira desta categoria e deposita na outra, com a descrição
                           "Transfer to ..." / "Transfer from ..."
- Category.check_funds() → compara o valor pedido com o saldo de get_balance()
- Category.__str__()     → monta o extrato com f-strings: título centralizado (:*^30),
                           descrição cortada em 23 caracteres e valor alinhado (:>7.2f)

Funções praticadas:
- create_spend_chart()       → monta o gráfico de barras linha a linha: escala de 100 a 0,
                               separador e nomes das categorias na vertical
- calculate_spent()          → função interna: soma os gastos de todas as categorias
- calculate_single_spend()   → função interna: soma as retiradas (valores negativos) de uma
                               categoria
- individual_spent_percent() → função interna: percentual de gasto da categoria,
                               arredondado para baixo até a dezena com // 10 * 10
"""


class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
    
    def deposit(self, amount, description = ''):
          self.ledger.append({'amount': amount, 'description': description})
     
    
    def withdraw(self, amount, description = ''):
    
        if  self.check_funds(amount):
            self.ledger.append({'amount': amount * -1, 'description': description})
            return True
        else:
            return False
    
    def get_balance(self):

        balance = 0;
        
        for data in self.ledger:
            balance += data['amount']
        return balance
    

    def transfer(self, amount, category):
        
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        else:
            return False
    
    def check_funds(self, amount):
        
        if amount > self.get_balance():
            return False
        else:
            return True
    
    def __str__(self):
        
        transactions = '\n'.join(
            f"{item['description'][:23]:<23}{item['amount']:>7.2f}"
            for item in self.ledger
        )
        return f"{self.name:*^30}\n{transactions}\nTotal: {self.get_balance():.2f}"


def create_spend_chart(categories):

    def calculate_spent(categories):
        total_spend = 0
        for category in categories:
            total_spend += calculate_single_spend(category)
        return total_spend
    
    def calculate_single_spend(category):
        total_spent = 0
        for item in category.ledger:
            if item['amount'] < 0:
                total_spent += (item['amount'] * -1)
        return total_spent
    
    def individual_spent_percent(category):
        total = calculate_spent(categories)
        if total == 0:
            return 0
        return (calculate_single_spend(category) / total * 100) // 10 * 10
    
    
    lines = []
    max_length = max(len(category.name) for category in categories)
    
    
    lines.append('Percentage spent by category')
    
    for level in range(100, -1, -10):
        line = f"{level:>3}| "
        for category in categories:
            if individual_spent_percent(category) >= level:
                line += 'o' + '  '
            else:
                line += ' ' + '  '
        lines.append(line)
            
    lines.append('    ' + '-' * (3 * len(categories) + 1))
    for i in range(max_length):
        line = '     ' + ''
        for category in categories:
            if i < len(category.name):
                line += category.name[i] + '  '
            else:
                line += ' ' + '  '
        lines.append(line)
    
    return '\n'.join(lines)
        
    
        

categories = []

Category1 = Category('Comida')
Category2 = Category('Despesas')
Category3 = Category('Cinema')



Category1.deposit(100, "Deposit")
Category1.deposit(100, "Deposit")
Category1.deposit(100, "Deposit")
Category1.withdraw(50, "WithDraw")
Category1.withdraw(50, "WithDraw")
Category1.withdraw(50, "WithDraw")


Category2.deposit(100, "")
Category2.deposit(100, "")
Category2.deposit(100, "")
Category2.withdraw(50, "")
Category2.withdraw(50, "")
Category2.withdraw(50, "")


Category3.deposit(100, "")
Category3.deposit(100, "")
Category3.deposit(100, "")
Category3.withdraw(50, "")
Category3.withdraw(50, "")
Category3.withdraw(50, "")

categories.append(Category1)
categories.append(Category2)
categories.append(Category3)


print(Category1)
print()
print(create_spend_chart(categories))
