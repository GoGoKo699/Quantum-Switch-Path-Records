# Learning guide · Path records in a quantum switch

## Bridge from the literature

Read [Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§4.4–4.7, 5.3–5.4 and 9.5.

Use the book’s channel and coherent-measurement descriptions for one labeled slot and the monitor. Keeping a common environment index across two interfering orders is essential. For the fidelity score the channel acts on half a Bell pair with acceptance probability included before normalization. The symmetry remaining after records and the random segmentation calculation are derived here.

## Map of the argument

Eleven steps specify the routing and record model. The proof phase follows the surviving symmetries through to a physically defined controller measurement. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [What does a single channel output?](../science/model.md) | Express complete depolarization as a uniform Pauli draw. | Source bridge |
| M02 | [What is an order?](../science/model.md) | Label paths by permutations of distinct slots. | M01 |
| M03 | [Which environment index is shared?](../science/model.md) | Use one Kraus index per slot across interfering paths. | M02 |
| M04 | [Why is the initial state restricted?](../science/model.md) | Prevent payload information from entering the controller directly. | M03 |
| M05 | [What does the monitor retain?](../science/model.md) | Distinguish a completed set from its internal ordering. | M04 |
| M06 | [When does dephasing occur?](../science/model.md) | Compare the two recorded sets at every marked boundary. | M05 |
| M07 | [Why can the sets be given away in a bound?](../science/model.md) | Enlarge the receiver’s available record. | M06 |
| M08 | [How do segments arise?](../science/model.md) | Subtract successive nested sets to identify their members. | M07 |
| M09 | [Which corrections are permitted?](../science/model.md) | Condition a target unitary on the control measurement. | M08 |
| M10 | [What does success mean?](../science/model.md) | Separate acceptance probability from conditional Bell overlap. | M09 |
| M11 | [Which aspect is asymptotic?](../science/model.md) | Let fidelity approach one while counting accepted mass. | M10 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M12 | [How do two products differ?](../science/proof.md) | Compute commutation signs by adjacent swaps. | M11 |
| M13 | [What is observable through order?](../science/proof.md) | Separate relative phases from a common target Pauli. | M12 |
| M14 | [Which relabelings preserve those phases?](../science/proof.md) | Permute the three axes independently in each segment. | M13 |
| M15 | [Why remain uniform after readout?](../science/proof.md) | Apply transitivity to nonzero labels within each fiber. | M14 |
| M16 | [Can nonzero products cancel?](../science/proof.md) | Derive the random-walk identity probability. | M15 |
| M17 | [Which correction maximizes fidelity?](../science/proof.md) | Expand the correction in the Pauli basis. | M16 |
| M18 | [How much bad mass is possible?](../science/proof.md) | Convert a fidelity deficit to an acceptance bound. | M17 |
| M19 | [How likely is the all-zero event?](../science/proof.md) | Average the product of segment probabilities over cuts. | M18 |
| M20 | [What state works for arbitrary cuts?](../science/proof.md) | Factor uniform orders after conditioning on the records. | M19 |
| M21 | [Why project onto cyclic symmetry?](../science/proof.md) | Average the shift representation in each segment. | M20 |
| M22 | [Which record is needed?](../science/proof.md) | Implement permutations of positions without reading slot names. | M21 |
| M23 | [What determines an orbit phase?](../science/proof.md) | Commute the moved prefix past the remainder. | M22 |
| M24 | [When is the test certain?](../science/proof.md) | Check the sign of every prefix against a zero product. | M23 |
| M25 | [Why do prefix labels decorrelate?](../science/proof.md) | Invert the map from increments to partial sums. | M24 |
| M26 | [How often does a nonzero segment pass?](../science/proof.md) | Evaluate a squared mean of signs. | M25 |
| M27 | [What makes a short segment dangerous?](../science/proof.md) | Compare its false pass probability with a long one. | M26 |
| M28 | [How can short segments be excluded?](../science/proof.md) | Bound near-edge and close-pair cut events. | M27 |
| M29 | [What acceptance is left?](../science/proof.md) | Separate true mass and vanishing false passes. | M28 |
| M30 | [How does monitoring change the limit?](../science/proof.md) | Compare the single-orbit case with the randomly segmented construction. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)

## What changes if the receiver accepts more often?

Enumerate one and two nonzero segment labels. Why does the same best overlap require different Pauli corrections? With no cuts, use this fact to double the perfect-branch acceptance and compute the resulting fidelity.

[Work through the argument](../science/acceptance-frontier.md) · [Check a finite case](../verification/check_acceptance_frontier.py)
