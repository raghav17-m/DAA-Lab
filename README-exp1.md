# Interpolation Search — Visualizer

A college lab experiment on the **interpolation search** algorithm: a Python
implementation with a benchmark, plus a single-file interactive web app that
visualizes each probe step by step.

**Live demo:** open `index.html` directly, or enable GitHub Pages for this
repo (Settings → Pages → deploy from `main` branch, root folder) and share
the generated link.

## What's inside

| File | Purpose |
|---|---|
| `interpolation_search.py` | The algorithm (`interpolation_search`), a verbose/traced version for teaching, and a small benchmark comparing it to binary and linear search. |
| `index.html` | Interactive visualizer — enter an array and a target, then run or step through the search on a grid, with a live step log. |

## How the algorithm works

Instead of always probing the midpoint like binary search, interpolation
search estimates *where* the target likely sits, assuming roughly uniform
value distribution:

```
pos = low + ((target - arr[low]) * (high - low)) / (arr[high] - arr[low])
```

If `arr[pos] == target`, done. Otherwise the window shrinks to `[pos+1, high]`
or `[low, pos-1]`, same as binary search — only the probe point differs.

**Complexity**

| Case | Time |
|---|---|
| Average (uniformly distributed data) | O(log log n) |
| Worst case (skewed data) | O(n) |
| Space | O(1) |

## Running the Python version

```bash
python3 interpolation_search.py
```

This prints a few sample searches and a timing comparison against binary
search and linear search on 100,000 elements.

## Using the visualizer

1. Open `index.html` in a browser (no build step, no dependencies to install).
2. Enter a sorted, comma-separated array and a target value.
3. Click **Run search** to see the full trace at once, or **Step** to advance
   probe by probe. **Random array** generates a new sorted array and target.
4. The grid shows the current `low` / `high` window (dimmed cells are
   eliminated) and the current probe (`pos`), with a step log below.

## Uploading to GitHub

```bash
git init
git add .
git commit -m "Interpolation search lab experiment"
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin main
```

Then, optionally, turn on GitHub Pages (Settings → Pages → Source: `main`
branch, `/ (root)`) to get a shareable link to the visualizer.

## Notes for the lab report

- Interpolation search only works correctly on **sorted** data, and its
  average-case speedup over binary search depends on the data being
  roughly **uniformly distributed** — on skewed data it degrades toward
  O(n), which the `benchmark()` function in `interpolation_search.py` can
  be used to demonstrate empirically.
