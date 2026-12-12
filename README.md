# Two primes and five positive powers of two

**Peiwei Wu and Qian Peng**  
Correspondence to [Qian Peng](mailto:qianpeng@student.unimelb.edu.au).

Every sufficiently large even integer $X$ is a sum of two primes and exactly five positive powers of two. The result is unconditional.

Put $L=\lfloor\log_2 X-\sqrt{\log_2 X}\rfloor$. Let $R_j(X)$ count ordered representations

$$
X=p+p'+2^{k_1}+\cdots+2^{k_j},\qquad 1\le k_i\le L,
$$

with weight $(\log p)(\log p')$. Primes and exponents may repeat. The bounds are

$$
R_5(X)>\frac{XL^5}{1000},\qquad
R_6(X)>\frac{XL^6}{100},\qquad
R_7(X)>\frac{XL^7}{10}.
$$

The threshold is ineffective. The least admissible number of powers remains open.

## Proof

The [manuscript](main.tex) retains the target phase in a signed Fourier coefficient. A transfer inequality bounds the exceptional set of a cubic in the normalized doubling sum. Averaging the first and last blocks of the orbit on rational arcs controls near-maximal character sums. Heath-Brown's zero-density estimates, difference energy and bounds on subset products handle the other levels.

A Bombieri--Vinogradov projection locates at least $(\log 2)/4$ of the normalized prime-digit energy where the doubling sum is small, outside the fixed rational arcs. Pairing denominators $q$ and $3q$ preserves the dependence on $X$ modulo three. Section 8 gives independent proofs for six and seven powers using the classical pointwise estimate for primes.

## Reproduce the finite checks

Use Python 3.9 or later with the standard library. From the repository root run

```sh
python3 -W error -I -B verify_goldbach_linnik_r5.py
python3 -O -W error -I -B verify_goldbach_linnik_r5.py
```

Both runs should produce identical output ending with `PASS: finite checks for the five-, six- and seven-power arguments`. The [verifier](verify_goldbach_linnik_r5.py) checks the 113 transfer witnesses, polygon and orbit bounds, finite exponent comparisons, residue sums for 184 denominator pairs, tail bounds and final arithmetic. It also enumerates the six small moduli in the six-power proof directly. The analytic arguments and limiting steps are in the manuscript. Published sieve and singular-series bounds are inputs to the calculation.

## Build the manuscript

With Tectonic installed, run

```sh
tectonic main.tex
```

## Author contributions and use of AI

Peiwei Wu and Qian Peng conceived the research program, shaped the mathematical framework and proof strategy, and take responsibility for the content of the paper. An AI assistant (Antigravity) contributed to proof exploration, verification scripting, and manuscript drafting.

## License

[MIT](LICENSE)
