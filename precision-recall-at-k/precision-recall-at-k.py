def precision_recall_at_k(rd: list, rv: list, k: int) -> list[float]:
    """
    Returns [precision, recall] as a list of two floats.
    """
    rt=set(rv)#we need to remove the redundant items in relevant ones
    c=set()#cardinality is needed, so duplication should be removed.
    for _ in rd[:k]:#only top k recommendations should be recommended, the list can have more than k itemes
        if(_ in rt):#only matches of rd(upto k) and user relevant
            c.add(_)#add the matches, since its alist
    p=len(c)/k#precision at k:no(user relevant ones intersection with recommended upto k)/k
    r=len(c)/len(rt)#recall at k:no(user relevant ones intersection with recommended upto k)/no of relevant items
    return [p,r]#list of precision and recall