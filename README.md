# Infinite exchangeability with a three-body mean-field interaction

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Cubic_Exchangeability.pdf) · [LaTeX source](Cubic_Exchangeability.tex) · [Finite checks](check_cubic.py)

AI-assisted research preprint. It has not undergone independent peer review.

## Question 1.8 of Liggett, Steif and Tóth

[The original question, page 873](https://arxiv.org/pdf/math/0512191#page=7) concerns a Curie–Weiss spin system with weights proportional to

$$\exp\left(hS+\frac{J_2S^2}{2n}+\frac{J_3S^3}{6n^2}\right),\qquad S=\sum_{i=1}^n\sigma_i.$$

Must a fixed nonzero cubic coupling eventually prevent extension to an infinite exchangeable sequence? See also [Annals of Probability 35 (2007), 867–914](https://doi.org/10.1214/009117906000001033).

## Results

**Theorem 1 gives a negative answer.** For example, take $J_2=1$ and $J_3=1/300$. For every system size and every external field, the law is a mixture of iid spin laws. The mixing measure can depend on the system size. For general $J_2=a>0$ the proof covers all $|J_3|\le a^{3/2}/(300\max(\sqrt a,1/\sqrt a))$.

Theorem 2 treats analytic perturbations of the quadratic interaction. A finite contour gives a positive density with exponentially small errors in its transform. A polynomial correction then matches the n+1 spin sums exactly while preserving positivity.

## Verification

With TeX Live and Python 3.9 or later, run

~~~sh
pdflatex -halt-on-error Cubic_Exchangeability.tex
pdflatex -halt-on-error Cubic_Exchangeability.tex
python3 check_cubic.py
~~~

The independent finite calculation tests the two Hankel matrices of configuration weights at zero field, unit quadratic coupling and both signs of the cubic coupling of magnitude 1/300. It covers sizes 1 through 24 and 32, 40, 48, 64, 80, 96. Integer Taylor enclosures and fraction-free elimination certify 1,380 positive leading principal minors in 120 matrices. The general result rests on the proof in the paper.

**MSC 2020** 60G09, 82B20, 44A10, 44A60

**Keywords** Thomas Liggett, Jeffrey Steif, Bálint Tóth, Curie–Weiss model, three-body interaction, infinite extendibility, exchangeability, de Finetti mixture, finite moment problem.
