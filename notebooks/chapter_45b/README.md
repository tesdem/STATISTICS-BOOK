# Chapter 45B — Next-Generation Computing and the Transformation of Statistical Science

Companion repository folder for *Statistics: The Science of Evidence, Uncertainty and Decision-Making*.

## WHAT / WHY / HOW
This reproducible, **CPU-only** Jupyter notebook compares Monte Carlo precision, chunked numerical precision, distributed/federated aggregation, differential-privacy noise, and **idealised theoretical** quantum query scaling. These are conceptual demonstrations, **not hardware benchmarking or observed statistical evidence**.

Run from this folder:
```bash
python -m pip install -r requirements.txt
python -m jupyter nbconvert --to notebook --execute --inplace Chapter_45B_Next_Generation_Computing.ipynb
python scripts/verify_outputs.py
```
You may alternatively run all cells in Jupyter. Required software: Python 3.10+.

## Files
- `Chapter_45B_Next_Generation_Computing.ipynb`: executed laboratory
- `figures/`: figure outputs corresponding to manuscript Figures 45B.1–45B.4
- `outputs/`: numerical tables, summary JSON
- `scripts/verify_outputs.py`: reproducibility assertions
- `SOURCE_NOTES.md`: sources, scope, limitations

## Scientific boundaries
- All numerical datasets are **synthetic** and generated locally with a fixed seed.
- Quantum figure is a theoretical scaling analogy; **no quantum processor or quantum algorithm is run**.
- Differential privacy guarantee described applies to one single bounded-mean Laplace release; composition is not implemented.
- Local site aggregation is not secure aggregation or production federated learning.
- Published numerical metrics depend on the stated software environment and can differ slightly due to floating-point rounding.

## Upload
Copy this entire folder into `https://github.com/tesdem/STATISTICS-BOOK/chapter_45b/` on a local clone, then commit and push. The new folder is not uploaded automatically.
