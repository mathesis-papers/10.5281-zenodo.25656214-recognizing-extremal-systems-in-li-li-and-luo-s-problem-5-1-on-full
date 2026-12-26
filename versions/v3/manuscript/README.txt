Recognizing extremal systems in Li, Li, and Luo's Problem 5.1 on full character spectra
Haobo Ma and Wenlin Zhang, 25 December 2026

Build the four-page note with Tectonic 0.17.0 from this directory.

    tectonic note.tex

The bibliography is inline. The PDF links the Lean statements of Theorem 1
and Corollary 2. Equation (2) for arbitrary f < m, the budget equivalence
and Theorem 3 have written proofs.

For the binary examples, run Python 3.9 or later with assertions enabled.

    python3 verify.py

For each (k,r) the two rows give the largest possible size of a full
system and the next size. Vectors are integers under bitwise XOR.
The program enumerates multisets of nonzero vectors, tests spanning,
and computes all characters by adding multiplicities inside each flat.
It compares fullness with both the basis profile and the prescribed
values in Theorem 3. The checks at the next size use the same formulas
with the larger n as finite comparisons.

The last column counts spanning multisets missing just one prescribed
value among those tested, in order of increasing i, at maximum size.
A dash marks a size above the bound. For example, 595,280,168 for
(k,r) = (3,1) refer respectively to omissions of 6, 5 and 3.

SHA-256 of the ten rows with header, UTF-8 and LF line endings
a36a4b27b3ed6ccc7c8ce191e0ff2127d0980c06e6ff7c9a6e696e9582adbda5
