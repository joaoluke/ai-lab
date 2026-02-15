# Configuração do Ambiente (Setup)

## Pré-requisitos
- Python 3.11+
- Git

## Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seousuario/ai-study-lab.git
   cd ai-study-lab
   ```

2. **Crie um ambiente virtual:**
   ```bash
   python -m venv .venv
   ```

3. **Ative o ambiente:**
   - Windows:
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - Linux/Mac:
     ```bash
     source .venv/bin/activate
     ```

4. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Registre o kernel no Jupyter:**
   ```bash
   python -m ipykernel install --user --name=ai-lab --display-name "AI Study Lab"
   ```

## Como Rodar
- **Notebooks**: Execute `jupyter notebook` ou `jupyter lab` e navegue até a pasta `notebooks/`.
- **Scripts**: Execute via linha de comando, ex: `python src/embeddings/train_word2vec.py`.
