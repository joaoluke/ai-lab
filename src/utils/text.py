import re

def clean_text(text):
    """
    Realiza limpeza básica de texto:
    - Remove caracteres especiais
    - Converte para minúsculas
    """
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    return text

def tokenize(text):
    """
    Tokenização simples por espaço em branco.
    """
    return text.split()
