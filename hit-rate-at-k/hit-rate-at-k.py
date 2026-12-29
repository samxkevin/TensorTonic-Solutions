def hit_rate_at_k(r: list, gt: list, k: int) -> float:
    """
    Returns the fraction of users with a relevant item in their first k recommendations.
    """
    s=0;
    for i, j in zip(r, gt):
        if any(item in j for item in i[:k]):
            s+=1;
    if not gt:
        return 0;
    return s/len(gt)