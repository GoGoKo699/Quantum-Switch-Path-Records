# Path records in a quantum switch

**How often can a qubit pass almost perfectly through n completely depolarizing channels in coherent order?** If a monitor records the set of completed channels at each boundary independently with probability c/n, the largest asymptotic acceptance probability at conditional Bell fidelity tending to one is **exp(−3c/4)/4**.

| Expected cuts in the limit | Optimal near-perfect acceptance |
|---|---|
| 0 | 0.2500 |
| 1 | 0.1181 |
| 2 | 0.0558 |

The receiver learns where the cuts occurred. A uniform superposition of all orders and a cyclic symmetry test within each segment attain the bound without revealing the recorded sets. This construction uses n! order labels and makes no efficiency claim. The receiver measures the controller and may correct the target by a unitary.

## What changes if the receiver accepts more often?

The full limiting tradeoff is a sequence of straight lines. The first extra accepted trials have Bell fidelity 1/3. Even a receiver allowed to measure the order register and the transmitted qubit together cannot improve this curve. [Proof and example](science/acceptance-frontier.md)

## Read the argument

- [Which paths still interfere?](science/model.md)
- [Hidden Pauli axes and independent cyclic tests](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later with NumPy. From the repository root run

~~~sh
python3 verification/check.py
~~~

The length-four cyclic test passes with probability 7/16 and unnormalized Bell mass 1/4. The script enumerates orders within a cyclic orbit and also checks the Pauli cancellation law through six nonzero segments. The many-segment asymptotic uses the short-segment estimate.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
