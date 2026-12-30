# What changes if the receiver accepts more often?

Use the [monitored switch](model.md) with independent cut probability $`c/n`$. Enlarge the receiver to an arbitrary joint quantum operation on the data and controller, with a success flag and a qubit output. The reference half of the input Bell pair stays inaccessible. Write $`p`$ for acceptance and $`J`$ for the accepted Bell overlap before dividing by $`p`$. The tradeoff below is exact in the limit for every fixed $`c\ge0`$.

## Filling the acceptance budget

Let $`K`$ be the sum of independent Bernoulli and Poisson variables with parameters $`3/4`$ and $`3c/4`$, respectively. Define masses and values

```math
w_0=\Pr(K=0),\quad v_0=1,
\qquad
w_m=\Pr(K\in\{2m-1,2m\}),\quad
v_m=\frac{1+3^{1-2m}}4 \quad(m\ge1).
```

Accept mass in order of increasing $`m`$, taking part of the final class if necessary. In formulas, the best limiting unnormalized overlap at acceptance $`p`$ is

```math
J_*(p)=\sum_{m\ge0} v_m
\min\left\{w_m,\left[p-\sum_{i\lt m}w_i\right]_+\right\}.
```

At $`p=1`$ take the whole series. At every positive acceptance divide by $`p`$ for conditional fidelity. The first class has mass $`e^{-3c/4}/4`$, recovering the near-perfect threshold. With no monitoring, $`w_0=1/4`$ and $`w_1=3/4`$. Accepting half the trials gives $`J_*=1/3`$ and conditional fidelity $`2/3`$.

## Why a joint receiver obeys the same bound

Condition on cut positions, recorded sets and the zero or nonzero status of each segment product. The [permutation symmetry](proof.md) leaves the entire controller state unchanged under independent relabeling of the three nonidentity Paulis in each segment. The relative signs alone act on the controller, even for a mixed initial controller. Thus after conditioning, its state is independent of all remaining product orientations. Giving these classical conditions to a receiver can only improve its options.

If $`k`$ segments are nonzero the data and reference share a Bell-diagonal state. The identity label has probability $`[1+3(-1/3)^k]/4`$, each other label $`[1-(-1/3)^k]/4`$. The most likely label has probability $`v_m`$ for the specified class. With the independent controller absorbed into the recovery, let $`A_l`$ be the successful Kraus matrices on the data qubit. For every Bell label the acceptance is the same number $`a=\sum_l\mathrm{Tr}(A_l^\dagger A_l)/2`$, since the data marginal is maximally mixed. The unnormalized overlap satisfies

```math
\sum_b p_b\sum_l |\mathrm{Tr}(A_l P_b)/2|^2
\le v_m \sum_l\mathrm{Tr}(A_l^\dagger A_l)/2=v_m a
```

by Pauli orthogonality. A most likely Pauli correction followed by an independent coin attains that bound if the class and parity of $`k`$ are known. This proves the sorted budget rule with the finite segment-count distribution. Each nonempty segment independently has probability $`3/4`$ of a nonzero product, so the finite count has law $`\mathrm{Bernoulli}(3/4)+\mathrm{Binomial}(n-1,3c/(4n))`$ with independent terms. It converges in total variation to $`K`$.

## Learning the class without the recorded sets

Use the same uniform order state as for [near-perfect acceptance](proof.md). Measure the cyclic test in every segment and count failures. Zero products always pass and a nonzero product in a segment of length $`L`$ passes with probability $`1/L`$. With probability $`1-O_c(n^{-1/2})`$ no segment is shorter than $`\lfloor\sqrt n\rfloor`$. On these good lengths, the union bound for any wrong classification, averaged over the number of segments, is at most $`(1+c)/\lfloor\sqrt n\rfloor`$. Thus the estimated count disagrees with the actual one with vanishing probability. Use identity for an even count and any fixed nonidentity Pauli for an odd count, then apply the budget rule. The changes in both scores vanish, including at breakpoints. If exact acceptance at finite length is desired, random thinning or accepting additional rejected outcomes changes overlap by at most the probability adjusted.

This calculation uses [cyclic-order interference](https://arxiv.org/abs/2005.00618) and the independent cuts in this model. It prices a single attempted transmission with $`n!`$ controller labels. It makes no asymptotic channel-capacity or circuit-size claim.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_acceptance_frontier.py) with `python3 verification/check_acceptance_frontier.py`. Its final line ends in `OK`. The finite enumeration verifies the orientation classes. It leaves the joint recovery bound and cyclic classification to the proof.

[Learning route](../learning/README.md) · [Project overview](../README.md)
