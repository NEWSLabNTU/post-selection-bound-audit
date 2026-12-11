# Independent hand calculations

All numbers below are **synthetic abstract utility**, not meters or millimeters.
The accompanying JSON contains these manually transcribed expected fractions.

## Window 1 (historical gate 1, selected A/x)

| pair | deletion | swap | fill = swap - deletion | uniform-pair p |
|---|---:|---:|---:|---:|
| A/x | 5 | 3 | -2 | 1/3 |
| A/y | 5 | -1 | -6 | 1/3 |
| B/z | 1 | 4 | 3 | 1/3 |

- Outgoing marginal: A=2/3, B=1/3. Conditional incoming is uniform within each row.
- Row fill means: A=(-2-6)/2=-4; B=3.
- E deletion=(5+5+1)/3=11/3; E fill=(-2-6+3)/3=-5/3.
- R=(3-1+4)/3=2. U=3=5+(-2), D=3-2=1.
- Deletion-selection term=5-11/3=4/3.
- Outgoing-fill-selection term=-4-(-5/3)=-7/3.
- Fexcess=-2-(-4)=2, **positive while selected fill is negative**.
- D=4/3-7/3+2=1.
- Hswap=max(0,3,-1,4)=4; row-fill oracle=max(-2,-6)=-2;
  fixed-gate deletion oracle=max(5,1)=5. No no-op is added to the last two.

### A different random mechanism, not the default

First choosing outgoing uniformly and then incoming uniformly gives p=(1/4,1/4,1/2).
R_alt=(3-1)/4+4/2=5/2, E deletion=3, E fill=-1/2.
With this mechanism throughout: D_alt=3-5/2=1/2 and
(5-3)+(-4+1/2)+2=2-7/2+2=1/2.
Mixing default D=1 with those alternate three terms gives 1 versus 1/2, so closure fails.
This is a diagnostic counterexample, not a proposed change of reference mechanism.

## Window 2 (historical gate 0; predetermined B/z)

| pair | deletion | swap | fill | uniform-pair p |
|---|---:|---:|---:|---:|
| A/x | -2 | -3 | -1 | 1/3 |
| B/y | -4 | -8 | -4 | 1/3 |
| B/z | -4 | -6 | -2 | 1/3 |

Deletion-only outgoing C has gain 100 but no legal swap. It is excluded from the
fixed-gate deletion oracle. R=(-3-8-6)/3=-17/3; E deletion=-10/3;
E fill=-7/3; B's row mean=-3.
Historical gate 0 makes every policy contribution and gate-fixed component oracle 0.
Hswap=max(0,-3,-8,-6)=0.

The forced diagnostic only opens the gate on **the supplied B/z**, although A/x
has higher swap gain. Thus U=-6, deletion=-4, fill=-2;
D=-6+17/3=-1/3; deletion term=-4+10/3=-2/3;
outgoing-fill term=-3+7/3=-2/3; Fexcess=-2+3=1.
The three terms sum to -1/3. Row oracle=-2, deletion oracle=-2 (not 0 or 100).

## Common unequal window weights (1, 3), normalized (1/4, 3/4)

Historical action rate=1/4; Ubar=3/4, deletion=5/4, fill=-1/2;
E[gR]=1/2, Dbar=1/4; the three terms are (1/3,-7/12,1/2).
Every action-conditional metric divides its zero-extended mean by the **same** 1/4,
recovering the window-1 value, e.g. conditional U=3 (not unweighted mean 3/2).
Rbar=(2+3*(-17/3))/4=-15/4, so E[g]E[R]=-15/16 != E[gR]=1/2.

For R_swap both legal windows act, using their exact expected gains, not the
historically selected gains: Ubar=Rbar=-15/4; deletion=-19/12; fill=-13/6;
all three expected selection terms are zero. The expected row oracle is
window 1: (2/3)*(-2)+(1/3)*3=-1/3;
window 2: (1/3)*(-1)+(2/3)*(-2)=-5/3;
weighted mean=(-1/3+3*(-5/3))/4=-4/3.
The expected fixed-gate deletion oracle=(5+3*(-2))/4=-1/4.

For forced selected actions Ubar=(3+3*(-6))/4=-15/4;
deletion=-7/4, fill=-2; Dbar=0;
the three terms are -1/6, -13/12, 5/4 (sum zero).
Its row oracle=-2; fixed-gate deletion oracle=-1/4; Hswapbar=1.

## Explicit nonuniform joint probability, same legal set

In window 1 use p=(1/2,1/6,1/3). A marginal stays 2/3 but its conditional
probabilities become (3/4,1/4), not uniform. Row-A fill mean=-3;
R=3/2-1/6+4/3=8/3; E deletion=11/3; E fill=-1;
U=3, D=1/3; decomposition=4/3+(-2)+1=1/3.

## Component-oracle sums are not swap oracles

Two singleton rows: A has deletion 10, swap 11, fill 1; B has deletion 0,
swap 9, fill 9; actual selected row B and gate 1. The row-fill oracle is 9,
the fixed-gate deletion oracle is 10, but Hswap=11, **not** 9+10=19.
These maxima combine incompatible outgoing choices.

## Explicit toy calendar-day weighting versus a different within-day hierarchy

Days=(d1,d1,d1,d2), values=(0,0,12,0). Toy day-equal/window-equal weights are
(1/6,1/6,1/6,1/2), giving 2. Window-equal weights would give 3.
Within d1, suppose the first two windows belong to recording r1 and the third
to recording r2. Day-equal/recording-equal/window-equal weights would instead
be (1/8,1/8,1/4,1/2), giving 3. Both are day-equal, but their within-day hierarchy
differs. Nothing here selects the production hierarchy. Vehicle-day equal
weights are not labeled calendar-day equal.

## Ratio of means versus mean of ratios

With common weights (1/4,3/4), numerators=(2,9), denominators=(1,3):
ratio of weighted means=(29/4)/(5/2)=29/10;
weighted mean of per-window ratios=(1/4)*2+(3/4)*3=11/4.
They differ. The implemented action-conditional mean is the ratio
E[a*g*value]/E[a*g], not an average of windowwise divisions g*value/g;
the latter is undefined on zero-gate windows.
