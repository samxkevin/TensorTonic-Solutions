import numpy as np

def bag_of_words_vector(tokens, vocab,srf=None):
    """
    We must return: np.ndarray of shape (len(vocab),), dtype=int
    """
    srf=np.zeros(len(vocab),dtype=int)
    for t in tokens:
        if t in vocab:srf[vocab.index(t)]+=1
    return srf