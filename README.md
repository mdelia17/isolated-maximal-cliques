# Isolated Maximal Clique Enumeration

A Python implementation of the algorithms for enumerating avg-ℓ-isolated and max-ℓ-isolated maximal cliques described in the works listed below. The official implementation accompanying the paper is written in OCaml.

## Usage

Requires Python 3 and NetworkX:

```bash
pip install networkx
```

```bash
python main.py --file graph.txt --avg --heur combo -l 2
python main.py --file graph.txt --max --heur combo -l 2
```

The input is an edge list of a simple undirected graph with integer vertex IDs. Available pruning strategies are `none`, `size`, `degree`, `softcore`, `degeneracy`, and `combo`.

By default, the program prints the number of isolated maximal cliques. Use `--verbose` to print the cliques themselves.

## References

- **Extended journal version:** M. D'Elia, I. Finocchi, and M. Patrignani. [Efficient enumeration of isolated maximal cliques for scalable graph mining](https://doi.org/10.1016/j.eswa.2026.135255). *Expert Systems with Applications*, 337, 135255, 2027.
- **Preliminary conference version:** M. D'Elia, I. Finocchi, and M. Patrignani. [Engineering Algorithms for ℓ-Isolated Maximal Clique Enumeration](https://doi.org/10.1007/978-981-95-7127-7_36). *WALCOM 2026*, LNCS 16444, pp. 545–559, 2026.
- **Technical report:** M. D'Elia, I. Finocchi, and M. Patrignani. [Engineering Algorithms for ℓ-Isolated Maximal Clique Enumeration](https://arxiv.org/abs/2511.03525). arXiv:2511.03525, 2025.

## Citation

If you use this implementation in your research, please cite the extended journal version:

```bibtex
@article{DEliaFP2027,
  author  = {Marco D'Elia and Irene Finocchi and Maurizio Patrignani},
  title   = {Efficient enumeration of isolated maximal cliques for scalable graph mining},
  journal = {Expert Systems with Applications},
  volume  = {337},
  pages   = {135255},
  year    = {2027},
  doi     = {10.1016/j.eswa.2026.135255},
  url     = {https://doi.org/10.1016/j.eswa.2026.135255}
}
```
