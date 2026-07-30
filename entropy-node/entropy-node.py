import numpy as np

def entropy_node(y):
    """
    Computing entropy for a single node using stable logarithms.
    """
    if len(y)==0:return 0.0
    _,c=np.unique(y,return_counts=True)
    p=c/len(y)
    return -np.sum(p*np.log2(p))