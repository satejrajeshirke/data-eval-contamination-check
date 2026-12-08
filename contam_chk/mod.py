def overlap_rate(train, test):
    t_set = set(train)
    return round(sum(1 for x in test if x in t_set) / len(test), 4) if test else 0.0
