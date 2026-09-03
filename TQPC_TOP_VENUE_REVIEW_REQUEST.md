# Independent review brief: Is TQPC a genuinely standout top-venue idea?

## Purpose

Independently assess the current TQPC research idea. Do not assume that novelty,
importance, or publishability follows from the authors' framing. No TQPC pilot
has been run, so do not invent empirical results.

## Files to inspect

Read these local artifacts in full or inspect the directly relevant sections:

- `/home/ubuntu/research/self-study/2-材料生成/review.md`
- `/home/ubuntu/research/self-study/2-材料生成/RESEARCH_REVIEW.md`
- `/home/ubuntu/research/self-study/2-材料生成/RESEARCH_REVIEW_REQUEST.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/TQPC_CORE_LITERATURE_MANIFEST.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/23_2025_Conditional_Compatibility/full.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/24_2024_MaM/full.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/25_2026_OneFlowSBI/full.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/26_2026_MCFlow/full.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/27_2026_JFM/full.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/28_2026_CDLM_MPDC/full.md`
- `/home/ubuntu/research/self-study/2-材料生成/paper/29_2026_PDD/full.md`

## Method under review

The broad generic principle is not claimed as novel: learned conditional kernels
for different masks may fail to correspond to a single joint distribution, and
direct versus staged/path consistency has prior work.

The narrow candidate contribution is TQPC: a typed, quotient-aware cross-mask
endpoint consistency audit and training mechanism for crystal arbitrary-field
conditional generators. It would:

1. distinguish primitive fields, deterministic-derived fields, noisy observations,
   events, and latent variables;
2. define only legal nested observation/restriction paths;
3. compare direct and staged endpoint distributions on a physical crystal quotient
   that respects periodicity, cell/basis and supercell redescription, atom
   permutation, element labels, proper rotations, and any explicitly retained
   chirality semantics;
4. use a characteristic quotient kernel or an explicitly weaker finite-witness
   discrepancy, anchored to data/physics risk, to prevent wrong agreement;
5. add a consistency intervention only if a frozen strong crystal any-to-any
   baseline exhibits a reproducible, harmful, non-solver path discrepancy.

The current minimal proposed diagnostic is a frozen ordered-crystal model comparing
`empty -> (A, X)` with `empty -> A -> (A, X)`, with low/medium/high NFE and a
high-accuracy reference. TQPC development must stop if the pathology is absent,
vanishes with solver accuracy, or is equally fixed by generic consistency or a
structural joint model.

## Questions

Act as a very demanding senior reviewer. Answer each question directly.

1. Is TQPC, as currently specified, a genuinely new idea, a promising combination,
   or mainly a crystal-specific reformulation of existing path consistency?
2. Does the conceptual mechanism itself have a memorable/high-impact "hook"?
   Score current idea novelty, significance, technical depth, and top-venue
   potential from 1 to 10, separating confidence in the idea from evidence maturity.
3. Under what concrete positive P0/P1/P2 results would this become competitive for
   NeurIPS/ICML/ICLR? Which positive-looking results would still be insufficient?
4. Could TQPC alone plausibly support a top computational-materials journal paper?
   What additional physical/materials result would be required for venues such as
   Nature Materials or Energy & Environmental Science?
5. Give the strongest likely rejection paragraph.
6. Give a final verdict using exactly one label:
   `NOT A TOP-VENUE IDEA`, `PROMISING BUT UNPROVEN`, or
   `TOP-VENUE-CALIBER IF THE PREREGISTERED PATHOLOGY IS CONFIRMED`.

Be adversarial, evidence-grounded, and concise. Separate prior-work facts from your
inferences. Do not equate a new acronym with a new principle, and do not equate lack
of prior audit with proof of a real pathology.
