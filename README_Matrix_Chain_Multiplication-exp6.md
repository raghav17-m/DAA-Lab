# Matrix Chain Multiplication using Dynamic Programming

## Overview

This project implements the **Matrix Chain Multiplication (MCM)**
algorithm using **Dynamic Programming** to determine the most efficient
order for multiplying a sequence of matrices while minimizing the total
number of scalar multiplications.

## Features

-   Dynamic Programming solution
-   Computes the minimum multiplication cost
-   Generates the optimal parenthesization
-   Pure Python implementation

## Algorithm

1.  Store the minimum multiplication cost for every subproblem.
2.  Try every possible split position.
3.  Choose the split with the minimum cost.
4.  Reconstruct the optimal parenthesization.

## Time Complexity

-   **Time:** O(n³)
-   **Space:** O(n²)

## Requirements

-   Python 3.8+
-   Standard Library (`sys`)

## How to Run

``` bash
python exp6.py
```

## Sample Output

``` text
Minimum number of scalar multiplications:
15125

Optimal Parenthesization:
((A1(A2A3))((A4A5)A6))
```

## Applications

-   Compiler optimization
-   Scientific computing
-   Linear algebra
-   Database query optimization

## Project Structure

``` text
exp6.py
README.md
```

## License

This project is intended for educational and academic purposes.
