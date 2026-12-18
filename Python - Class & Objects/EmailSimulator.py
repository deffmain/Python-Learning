"""
Arquivo: EmailSimulator.py
Tema: Simulador de e-mail com várias classes que trabalham juntas

Classes praticadas:
- Email → guarda remetente, destinatário, assunto, corpo, a data e hora de criação
          (datetime.datetime.now()) e o estado de leitura (read)
- User  → cada usuário tem um nome e um Inbox próprio (composição)
- Inbox → guarda a lista de e-mails recebidos

Métodos praticados:
- Email.mark_as_read()       → marca o e-mail como lido
- Email.display_full_email() → marca como lido e mostra o e-mail formatado com
                               f-strings (alinhamento :<10 e centralização :-^29)
- Email.__str__()            → resumo de uma linha com o status Read/Unread e o
                               assunto cortado em 15 caracteres (:<15.15)
- User.send_email()          → cria um Email e entrega no inbox do destinatário
- User.check_inbox()         → mostra o inbox do usuário com Inbox.list_emails()
- User.read_email()          → repassa o número do e-mail para Inbox.read_email()
- User.delete_email()        → repassa o número do e-mail para Inbox.delete_email()
- Inbox.receive_email()      → acrescenta o e-mail à lista com append()
- Inbox.list_emails()        → numera os e-mails a partir de 1 com enumerate(start=1)
- Inbox.read_email()         → converte o número mostrado (a partir de 1) em índice
                               da lista, avisa se o inbox está vazio ou o número é
                               inválido e mostra o e-mail completo
- Inbox.delete_email()       → faz a mesma validação e remove o e-mail com del

Conceitos praticados:
- main() e if __name__ == '__main__' → a simulação só roda quando o arquivo é
                                       executado diretamente, não quando importado
"""

import datetime

class Email:
    def __init__(self, sender, receiver, subject, body):
        self.sender = sender
        self.receiver = receiver
        self.subject = subject
        self.body = body
        self.timestamp = datetime.datetime.now()
        self.read = False

    def mark_as_read(self):
        self.read = True

    def display_full_email(self):
        self.mark_as_read()
        print(f"\n{' Email ':-^29}")
        print(f"{'From:':<10}{self.sender.name}")
        print(f"{'To:':<10}{self.receiver.name}")
        print(f"{'Subject:':<10}{self.subject}")
        print(f"{'Received:':<10}{self.timestamp.strftime('%Y-%m-%d %H:%M')}")
        print(f"{'Body:':<10}{self.body}")
        print(f"{'':-^29}\n")

    def __str__(self):
        status = 'Read' if self.read else 'Unread'
        return f"[{status:<6}] From: {self.sender.name:<10} | Subject: {self.subject:<15.15} | Time: {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

class User:
    def __init__(self, name):
        self.name = name
        self.inbox = Inbox()

    def send_email(self, receiver, subject, body):
        email = Email(sender=self, receiver=receiver, subject=subject, body=body)
        receiver.inbox.receive_email(email)
        print(f'Email sent from {self.name} to {receiver.name}!\n')

    def check_inbox(self):
        print(f"\n{self.name}'s Inbox:")
        self.inbox.list_emails()

    def read_email(self, index):
        self.inbox.read_email(index)

    def delete_email(self, index):
        self.inbox.delete_email(index)

class Inbox:
    def __init__(self):
        self.emails = []

    def receive_email(self, email):
        self.emails.append(email)

    def list_emails(self):
        if not self.emails:
            print('Your inbox is empty.\n')
            return
        print('\nYour Emails:')
        for i, email in enumerate(self.emails, start=1):
            print(f'{i:>2}. {email}')

    def read_email(self, index):
        if not self.emails:
            print('Inbox is empty.\n')
            return
        actual_index = index - 1
        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        self.emails[actual_index].display_full_email()

    def delete_email(self, index):
        if not self.emails:
            print('Inbox is empty.\n')
            return
        actual_index = index - 1
        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        del self.emails[actual_index]
        print('Email deleted.\n')

def main():
    tory = User('Tory')
    ramy = User('Ramy')
    
    tory.send_email(ramy, 'Hello', 'Hi Ramy, just saying hello!')
    ramy.send_email(tory, 'Re: Hello', 'Hi Tory, hope you are fine.')
    tory.send_email(ramy, 'Quarterly budget review', 'The meeting is moved to Friday.')

    ramy.check_inbox()
    ramy.read_email(1)
    ramy.check_inbox()
    ramy.delete_email(1)
    ramy.check_inbox()

    
    
if __name__ == '__main__':
    main()
