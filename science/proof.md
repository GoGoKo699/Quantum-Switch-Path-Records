# Hidden Pauli axes and independent cyclic tests

## A bound even with the recorded sets revealed

Identify Pauli labels modulo phase with the additive group of binary pairs. The segment product label is the XOR of its slot labels. Products in different internal orders differ only by commutation signs. These signs can be computed by sorting each order to one fixed order with adjacent exchanges. A swap contributes a minus sign exactly for distinct nonidentity Paulis.

Condition on cut locations and the completed sets. This conditioning has probabilities determined by initial controller populations, independent of the Pauli draw. A path-independent product on the target factors out and the relative signs act on the controller. Arbitrarily permuting X,Y,Z in one segment preserves all those signs and acts by an invertible binary linear map on that segment’s product label. This remains true for mixed controllers and arbitrary readout. Consequently, even given all zero versus nonzero indicators and the measurement outcome, the nonzero segment products have independent uniform orientations among the three nonidentity labels. Independent permutations act transitively on the tuple of these orientations.

If k segments are nonzero, the net identity probability and the probability of each specified other Pauli are respectively

    p₀(k) = [1+3(−1/3)^k]/4,    p₁(k) = [1−(−1/3)^k]/4.

Indeed p₀(0)=1 and p₀(k+1)=(1−p₀(k))/3 by a single uniform step. For any k≥1 the largest probability is at most 1/3. Nonzero products can cancel, for instance with probability 1/3 for two segments. Such cancellation cannot be reliably identified.

A unitary correction U has conditional Bell fidelity Σ_a p_a |Tr(U P_a)/2|². The squared coefficients sum to one by Pauli orthogonality, so this fidelity is at most the largest posterior probability. Even allowing the receiver to know k, accepted mass with k≥1 therefore contributes at least two thirds of its weight to p(1−F).

Conditional on the sets, disjoint nonempty segments have independent uniform products. The unconditional probability of k=0 is

    q_n = E[4^(−R)] = (1−3c/(4n))^(n−1) / 4.

Thus p ≤ q_n + 3p(1−F)/2. Taking limits gives the upper bound with no assumption on the dimensions of controller auxiliaries.

## A measurement using the positions alone

Prepare equal amplitudes on all n! orders. On each segment of length L project onto invariance under cyclic shifts of the L **positions**. The projector is the average of the L shift operators. All segment tests commute and preserve the completed sets at cuts, so they require no knowledge of those sets. Accept only if every segment passes and use the identity data correction.

Condition on the completed sets for analysis. The order state factorizes into uniform superpositions of permutations within the respective segments, followed by their internal commutation signs. In each cyclic orbit, the amplitude signs relative to the first word equal the commutation signs between each moved prefix and the segment product. This follows by commuting the prefix past the rest of the word. The sign against its own product is positive. For total label zero all signs are positive and the test always passes.

For a given nonzero total and one fixed representative ordering, the L−1 proper nonempty prefix sums are independent uniform binary pairs. The map from the L original labels to these sums and the total is bijective. Hence the L relative signs consist of one fixed +1 and L−1 independent unbiased signs. The expected square of their average is 1/L. Every orbit has L distinct orders because slot names are distinct, so averaging over orbits gives that conditional false pass probability for the segment. Independence between different orbits is unnecessary.

## Short segments

For any integer h smaller than n, the probability of a segment shorter than h is at most 2hc/n + hc²/n. The two end regions require a cut near an edge, while an interior short segment requires two nearby cuts. On the complement any assignment with a nonzero segment passes all tests with probability at most 1/h by selecting the first such segment. Thus extra accepted mass beyond q_n is O(h/n+1/h) for fixed c. Taking h=⌊√n⌋ proves p→exp(−3c/4)/4 and F≥q_n/p→1.

At c=0 there is one segment and acceptance equals (1+3/n)/4. A single cyclic orbit suffices then. In the monitored apparatus the uniform all-order state permits tests on whatever segments the monitor leaves.

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)
