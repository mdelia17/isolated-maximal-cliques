import argparse
import sys
import networkx as nx
from algorithms import find_avg_iso_cliques, find_max_iso_cliques

VALID_HEURISTICS = {'none', 'size', 'degree', 'softcore', 'combo', 'degeneracy'}

def main():
    parser = argparse.ArgumentParser(description="Find average or maximum isolated cliques.")
    parser.add_argument("--file", required=True, help="Path to graph edge list file.")
    
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--avg", action="store_true", help="Run average isolation algorithm.")
    group.add_argument("--max", action="store_true", help="Run maximum isolation algorithm.")
    
    parser.add_argument("--heur", default="none", choices=VALID_HEURISTICS, help="Heuristic strategy.")
    parser.add_argument("-l", "--l", type=float, default=1.0, help="Isolation threshold parameter.")
    parser.add_argument("--verbose", action="store_true", help="Print cliques vertex IDs line by line.")

    args = parser.parse_args()

    try:
        G = nx.read_edgelist(args.file, nodetype=int)
    except Exception as e:
        sys.exit(f"Error reading file: {e}")

    adj = {node: set(G.neighbors(node)) for node in G.nodes()}

    if args.avg:
        cliques, _, _ = find_avg_iso_cliques(adj, l=args.l, heuristic=args.heur)
    else:
        cliques, _, _ = find_max_iso_cliques(adj, l=args.l, heuristic=args.heur)

    if args.verbose:
        for clique in cliques:
            print(" ".join(map(str, sorted(clique))))
    else:
        print(len(cliques))

if __name__ == "__main__":
    main()