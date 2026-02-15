import os
from datasets import load_dataset

# Garante que a pasta raw existe
os.makedirs("raw", exist_ok=True)

print("Baixando dataset HateBR (Sub-config: HateBR_offensive_level)...")
# eduagarcia/portuguese_benchmark contém múltiplos datasets, especificamos 'HateBR_offensive_level'
try:
    dataset = load_dataset("eduagarcia/portuguese_benchmark", "HateBR_offensive_level", split="train")
except Exception as e:
    print(f"Erro ao baixar HateBR: {e}")
    # Caso falhe, mantemos o anterior ou sugerimos verificar a conexão
    dataset = None

if dataset:
    # Este dataset costuma ter campos como 'sentence' ou 'text'
    # Vamos verificar as colunas disponíveis
    field = "sentence" if "sentence" in dataset.features else "text"
    
    print(f"Salvando {len(dataset)} exemplos em raw/hatebr.txt...")
    with open("raw/hatebr.txt", "w", encoding="utf-8") as f:
        for item in dataset:
            f.write(item[field] + "\n")
    print("Concluído! O arquivo raw/hatebr.txt está pronto.")
else:
    print("Não foi possível carregar o dataset HateBR.")

print("\nProcesso finalizado.")