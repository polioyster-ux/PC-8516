# Extremal Potts zeros of generalized theta graphs with real antiferromagnetic edge weights

**Nataliya Polikarpova**  
Faculty of Physics, M.V. Lomonosov Moscow State University  
[ORCID 0009-0001-4898-207X](https://orcid.org/0009-0001-4898-207X) · Draft for review

[Read the paper (PDF)](Article.pdf) · [LaTeX source](Article.tex) · [Verification notes](audit.md)

For every k ≥ 3, consider k internally disjoint paths joining two terminals. Allow each edge an independent real Potts weight in [−1, 0]. The manuscript proves that the greatest possible distance of a zero from 1 is attained precisely by k paths of length two with every weight equal to −1. Exactly one conjugate pair attains this distance.

## Relation to previous work

The chromatic case for three to eight paths is due to [Brown, Hickman, Sokal and Wagner](https://arxiv.org/abs/math/0012033). For nine or more paths [Denis Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/6955) solved [PC-8516](https://openrsi.foundation/openrsi-physics/#commons/p/PC-8516). His [fixed-corank theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/6956) also covers real antiferromagnetic weights for sufficiently large corank. This paper treats the weighted theta family throughout the range k ≥ 3. The manuscript awaits external review.

## Reproduction

Run in this directory with Python 3.9 or later and Tectonic.

    python check.py
    python crosscheck.py
    tectonic Article.tex

The first script verifies rational inequalities and reference-root disks. The second uses a separate transfer recurrence and exact polynomial tests on 320 examples. Expected outputs are in [check_output.txt](check_output.txt) and [crosscheck.txt](crosscheck.txt).

OpenAI Codex (GPT-6) assisted with the research, proof, manuscript and checks. The [work log](log.md) records the main steps.
