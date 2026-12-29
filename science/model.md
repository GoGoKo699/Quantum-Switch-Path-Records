# Which paths still interfere?

There are n independent, labeled qubit slots, each implementing ρ ↦ I/2 on states. An order register has basis vectors indexed by permutations π of the n slots. Prepare any controller state independent of the data, optionally with an auxiliary reference for the controller. Every order sends the same bare data qubit through each slot exactly once. There is no bypass, encoding or interleaved processing.

The coherent routing is the standard permutation switch. Choose the uniform Pauli Kraus decomposition of each slot. Draw independent uniform labels a_j from {I,X,Y,Z} once per slot and use the same draw in all paths. On order π apply the ordered product P_(π_n) … P_(π_1) on the data, then average over the labels. This prescription follows from the switch Kraus expression with one common Kraus index per slot across bra and ket. Unitary changes of each Kraus list cancel by orthogonality after summing. Independently redrawing labels per path would describe a different channel.

After each of the first n−1 positions, independently with probability c/n, a monitor copies the *set* of slot names completed so far into an orthogonal record, with c ≥ 0 fixed and n sufficiently large. Discarding that record dephases two orders precisely when the recorded sets differ. The receiver knows the marked positions. Conditioning also on the recorded sets gives a valid upper bound. These records are diagonal in the order basis and commute with the controlled products.

A cut pattern gives R=1+number of cuts contiguous segments of positive lengths. Once the sets are fixed, order differences can only permute the labels inside those segments. The receiver may perform any controller measurement, accept or reject by its result, and apply an outcome-dependent unitary on the qubit. No joint controller–data decoding is included.

## Score

Send half a Bell pair. Denote acceptance probability by p and squared overlap of the accepted, corrected output with the Bell pair by F. For sequences with F→1 the limsup of p is at most exp(−3c/4)/4. One sequence attains the limit. This counts accepted transmissions per use of the entire apparatus. It is neither an asymptotic coding capacity nor an exact finite-n heralding statement.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)
