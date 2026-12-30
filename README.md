# Commuting families of Hadamard matrices 3: high dimensions

**T. Banica and S. Pineda Montoya** (2026)

[Paper (PDF, 46 pages)](151.pdf) · [LaTeX source](151.tex) · [Code and reference files](code151/)

[Hexagon 2612.11660](https://hexagonmath.org/2612.11660v1) · [Zenodo 10.5281/zenodo.25772793](https://doi.org/10.5281/zenodo.25772793)

## How much does fixing an eigenbasis cost?

A symmetric $5\times5$ phase table gives 15 parameters in order 25. We prove that [15 is the maximum](151.pdf#page=16) for commuting $C^1$ families, including scalar multiples.

Now fix a particular matrix in the family and prescribe a common eigenbasis. The [three choices of basis](151.pdf#page=5) in the paper give local maxima of 11, 4 and 3 at the very same matrix.

In order 36 the symmetric construction gives 21 parameters. The [support counts](151.pdf#page=27) and subsequent geometric arguments give an upper bound of 23.

## Reproducing the calculations

Use Python 3.10 or later with the standard library. Keep Python assertions enabled. The directory called `code3-5-6` in the paper is [code151/](code151/) here.

Start in the repository root.

```sh
cd code151
python3 -B check.py
```

[check.py](code151/check.py) runs the order 25 and order 36 tests. [check25.py](code151/check25.py) reconstructs the kernels modulo 101 and 151 in temporary files and verifies all $2^{25}$ subset counts for each of the three bases by generating functions. The [reference output](code151/checks25.txt) gives kernel dimensions 11, 4 and 3.

For order 36, [profile_grid.py](code151/profile_grid.py) checks the 168 entries of the archived grid. The geometric exclusions are proved in the paper.

### Optional CUDA runs

The CPU checks above work without a GPU. To repeat the GPU calculations, run the following in `code151/` with the NVIDIA CUDA toolkit. The reference device used `sm_86`. Adjust the architecture flag for your GPU. The subset program reads [kernel25.txt](code151/kernel25.txt) for the calculation modulo 101.

```sh
nvcc -O3 -std=c++17 -arch=sm_86 subsets25.cu -o subsets25
./subsets25 > subsets25.cuda.out
nvcc -O3 -std=c++17 -arch=sm_86 budgets.cu -o budgets
./budgets > budgets.cuda.out
nvcc -O3 -std=c++17 -arch=sm_86 profile_grid.cu -o profile_grid
./profile_grid > profile_grid.cuda.out
```

Compare the numerical results with the archived runs. Device names, timings and build notes may differ.

| CUDA program | Reference output |
| --- | --- |
| [subsets25.cu](code151/subsets25.cu) | [gpu25.txt](code151/gpu25.txt) |
| [budgets.cu](code151/budgets.cu) | [budgets.txt](code151/budgets.txt) |
| [profile_grid.cu](code151/profile_grid.cu) | [profile_grid.txt](code151/profile_grid.txt) |

## Building the paper

Run `pdflatex 151.tex` three times from the repository root to resolve the contents and cross-references. The [computational section](151.pdf#page=45) describes how the programs relate to the proofs.
