# Minimum Spanning Tree Algorithms in Python

## Overview

This project implements two classic Minimum Spanning Tree (MST)
algorithms:

-   **Kruskal's Algorithm** (using Union-Find / Disjoint Set Union)
-   **Prim's Algorithm** (using a Min-Heap)

Both algorithms compute an MST for a connected, weighted, undirected
graph and print the selected edges along with the total cost.

## Features

-   Kruskal's Algorithm with Path Compression and Union by Rank
-   Prim's Algorithm using `heapq`
-   Adjacency List graph representation
-   Prints MST edges and total weight
-   Pure Python implementation (no third-party libraries)

## Algorithms

### Kruskal's Algorithm

-   Greedy algorithm
-   Sorts edges by weight
-   Uses Union-Find to avoid cycles

**Time Complexity:** O(E log E)

### Prim's Algorithm

-   Greedy algorithm
-   Expands the MST from a starting vertex
-   Uses a priority queue

**Time Complexity:** O(E log V)

## Requirements

-   Python 3.8+
-   Standard library only (`heapq`)

## Run

``` bash
python exp3.py
```

## Example Output

``` text
=== Kruskal's MST ===
Edge (0 - 3) Weight: 5
...
Total MST Cost: 39

=== Prim's MST ===
Edge (0 - 3) Weight: 5
...
Total MST Cost: 39
```

## File

-   `exp3.py` -- Implementation of Kruskal's and Prim's MST algorithms.

## License

This project is intended for educational and academic use.
