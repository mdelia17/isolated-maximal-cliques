def degeneracy(nodes, adj):
    if not nodes:
        return 0
    degrees = {v: len(adj[v] & nodes) for v in nodes}
    d = 0
    while degrees:
        v = min(degrees, key=degrees.get)
        deg = degrees.pop(v)
        d = max(d, deg)
        for u in adj[v] & degrees.keys():
            degrees[u] -= 1
    return d

def compute_d(heuristic_name, P, adj):
    if heuristic_name == 'size':
        return len(P)
    elif heuristic_name == 'degree':
        return max((len(adj[u] & P) for u in P), default=0) + 1
    elif heuristic_name == 'softcore':
        degrees = sorted((len(adj[u] & P) for u in P), reverse=True)
        d = 0
        for i, deg in enumerate(degrees, start=1):
            if deg >= i - 1:
                d = i
            else:
                break
        return d
    elif heuristic_name == 'degeneracy':
        return degeneracy(P, adj) + 1
    return None

def find_avg_iso_cliques(adj, l=1, heuristic='none'):
    if len(adj.keys()) == 0:
        return [], lambda: 0, lambda: 0

    cliques = []
    calls = [0]
    n_i_cliques = [0]

    def expand(R, P, X):
        calls[0] += 1
        if not P and not X:
            ext = sum(len(adj[n]) for n in R) - (len(R) * (len(R)-1))
            if ext < l * len(R):
                n_i_cliques[0] += 1
                cliques.append(R)
            return

        if len(P) != 0 and heuristic != 'none':
            k = len(R)
            AE = sum(len(adj[n] - P) for n in R) - (k * (k - 1))

            heuristics_to_check = ['size', 'softcore'] if heuristic == 'combo' else [heuristic]

            for h in heuristics_to_check:
                d = compute_d(h, P, adj)
                if d is not None and AE + k * (len(P) - d) >= l * (d + k):
                    return

        u = max(P | X, key=lambda v: len(P & adj[v])) if P or X else None
        for v in list(P - adj[u]) if u is not None else list(P):
            expand(R | {v}, P & adj[v], X & adj[v])
            P.remove(v)
            X.add(v)

    expand(set(), set(adj.keys()), set())
    return cliques, lambda: calls[0], lambda: n_i_cliques[0]

def find_max_iso_cliques(adj, l=1, heuristic='none'):
    if len(adj.keys()) == 0:
        return [], lambda: 0, lambda: 0

    cliques = []
    calls = [0]
    n_i_cliques = [0]

    def expand(R, P, X):
        calls[0] += 1
        if not P and not X:
            for v in R:
                if len(adj[v] - R) >= l:
                    return
            n_i_cliques[0] += 1
            cliques.append(R)
            return
        
        ext = []
        for v in R:
            e = len(adj[v] - P) - (len(R)-1)
            ext.append(e)

        if len(P) != 0 and heuristic != 'none':
            heuristics_to_check = ['size', 'softcore'] if heuristic == 'combo' else [heuristic]

            for h in heuristics_to_check:
                d = compute_d(h, P, adj)
                if d is not None:
                    pruned = False
                    for e in ext:
                        if e + (len(P)-d) >= l:
                            pruned = True
                            break
                    if pruned:
                        return

        u = max(P | X, key=lambda v: len(P & adj[v])) if P or X else None
        for v in list(P - adj[u]) if u is not None else list(P):
            expand(R | {v}, P & adj[v], X & adj[v])
            P.remove(v)
            X.add(v)

    expand(set(), set(adj.keys()), set())
    return cliques, lambda: calls[0], lambda: n_i_cliques[0]