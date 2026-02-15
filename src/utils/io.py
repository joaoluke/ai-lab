def load_text_file(filepath):
    """
    Carrega o conteúdo de um arquivo de texto.
    """
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def save_text_file(filepath, content):
    """
    Salva conteúdo em um arquivo de texto.
    """
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
