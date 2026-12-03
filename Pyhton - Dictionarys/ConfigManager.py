"""
Arquivo: ConfigManager.py
Tema: Gerenciador de configurações do usuário com dicionários

Funções praticadas:
- add_setting()    → desempacota a tupla confg em key, value; se key.lower() já existe
                     (operador in), recusa; senão grava settings[key.lower()] = value.lower()
- update_setting() → só atualiza settings[key.lower()] se a chave já existir; senão avisa
                     que a configuração não existe
- delete_setting() → remove a chave com del se ela existir; senão devolve 'Setting not found!'
- view_settings()  → dicionário vazio (not settings) devolve 'No settings available.'; senão
                     monta a lista com .items(), key.capitalize() e join() numa
                     expressão geradora, uma configuração por linha

Dados de teste: o dicionário test_settings (Theme, Notifications e Volume).
"""


def add_setting(settings, confg):

    key, value = confg


    if key.lower() in settings:
        return f"Setting '{key.lower()}' already exists! Cannot add a new setting with this name."
    else:
        settings[key.lower()] = value.lower()
        return f"Setting '{key}' added with value '{value}' successfully!"
    
    
def update_setting(settings, confg):
   
    key, value = confg

    if key.lower() in settings:
        settings[key.lower()] = value.lower()
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."


def delete_setting(settings, key):


    if key.lower() in settings:
        del settings[key.lower()]
        return f"Setting '{key}' deleted successfully!"
    else:
        return 'Setting not found!'

def view_settings(settings):

    if not settings:
        return 'No settings available.'
    
    return "Current User Settings:\n"+"\n".join(
        f'{key.capitalize()}: {value}' for key, value in settings.items()
    )+"\n"


test_settings = {
    'Theme': 'dark',
    'Notifications': 'enabled',
    'Volume': 'high'
}
