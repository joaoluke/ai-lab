import re
from collections import Counter

import numpy as np
from gensim.models import Word2Vec
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt


def tokenize(text: str):
    # deixa minúsculo e pega "palavras"
    text = text.lower()
    tokens = re.findall(r"[a-záàâãéèêíìîóòôõúùûç]+", text)
    return tokens


def make_sentences(tokens, window=10):
    """
    Word2Vec precisa de frases (lista de listas).
    Aqui, vamos criar "pseudo-frases" cortando a sequência em pedaços.
    """
    sentences = []
    for i in range(0, len(tokens), window):
        chunk = tokens[i:i+window]
        if len(chunk) >= 3:
            sentences.append(chunk)
    return sentences


def main():
    # 1) ler corpus
    # Ajustado para o novo arquivo em português
    with open("data/hatebr.txt", "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    tokens = tokenize(text)
    print("Total de tokens:", len(tokens))

    # 2) escolher top 3000 palavras (aumentado para PT-BR)
    counts = Counter(tokens)
    vocab_3000 = set([w for w, _ in counts.most_common(3000)])
    tokens = [t for t in tokens if t in vocab_3000]
    print("Tokens após filtrar top 3000:", len(tokens))
    print("Tamanho do vocabulário:", len(set(tokens)))

    # 3) criar "frases"
    sentences = make_sentences(tokens, window=12)
    print("Quantidade de pseudo-frases:", len(sentences))

    # 4) treinar Word2Vec (Skip-gram)
    model = Word2Vec(
        sentences=sentences,
        vector_size=100,
        window=5,
        min_count=2,
        sg=1,
        negative=10,
        epochs=15,
        workers=4
    )

    # 5) salvar modelo
    model.save("models/w2v_ptbr.model")
    print("Modelo salvo em models/w2v_ptbr.model")

    # 6) testar: figuras e palavras parecidas em Português
    def show_similar(word):
        if word not in model.wv:
            print(f"\n'{word}' não está no vocabulário.")
            return
        print(f"\nTop similares de '{word}':")
        for w, score in model.wv.most_similar(word, topn=10):
            print(f"  {w:15s}  {score:.3f}")

    # Palavras de teste em Português
    for test in ["brasil", "política", "bolsa", "futebol", "saúde", "crime"]:
        show_similar(test)

    # 7) Visualização 2D (PCA)
    # Pegue um conjunto de palavras pra plotar
    words_to_plot = list(model.wv.index_to_key[:200])  # top 200 mais frequentes
    vectors = np.array([model.wv[w] for w in words_to_plot])

    pca = PCA(n_components=2)
    points_2d = pca.fit_transform(vectors)

    plt.figure(figsize=(12, 8))
    plt.scatter(points_2d[:, 0], points_2d[:, 1], s=12)

    # coloca o texto de algumas palavras pra não virar bagunça
    for i, w in enumerate(words_to_plot[:60]):
        plt.text(points_2d[i, 0], points_2d[i, 1], w, fontsize=9)

    plt.title("Embeddings (Word2Vec) projetados em 2D com PCA")
    plt.show()


if __name__ == "__main__":
    main()
