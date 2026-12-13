# Review request: GeoEnclosure Experiment 2-2 (draft, English is authoritative)

Date: 2026-12-13. Ruling: the Judge chose reviews by ChatGPT (Astra) and Gemini, as for 2-1.

Attached: `CHAT_DRAFT_EXPERIMENT_2_2_NOTE_EN_20261213.md` and `figure_2_2_en.png`.

The derivation itself has already been reviewed by another AI (Muse), and the audit checked that the code matches the text. Please focus on the points below. For each issue, give the section, the sentence, and a proposed replacement.

1. **Strength of claims.** Is anything stated more strongly than the evidence allows (DIAGNOSTIC_ONLY, no proof, no speed comparison)? Is anything stated too weakly?
2. **Consistency of numbers.** Do the tables in the Summary, §5 and §6 agree with each other and with Figure 1?
   - Range ①: counted 3,704 = 1,240 + 2,464; undecided 392.
   - Range ②: counted 3,376 = 1,420 + 1,900 + 56; undecided 720 = 180 + 540.
   - Range ① comparison: both 3,704, only 2-2 0, only 2-1 156, neither 236.
   - Range ② comparison: both 3,234, only 2-2 142, only 2-1 332, neither 388.
3. **Clarity for a reader who has not read 2-1.** Can the reader follow §2 and §3? Is any symbol used before it is defined?
4. **English.** Plain, short sentences. Flag jargon that a structural engineer or an astronomer would not know.
5. **Record of failures (§9).** Is anything missing that a reader would want disclosed?

The maker of the package (Astra) is also the maker of the method in this note; please say so if a point concerns your own work, and keep that review separate.

## Review received: Muse (20:00 JST, relayed by the Judge)

- All numbers agree: tables, totals 4,096, the comparison, 8,191 calls, and Figure 1.
- Fix 1: the §7 placeholder must be filled before publication. The second checker has not yet been run on these ledgers. → Rewritten as "written from the format document alone; passed its own self-tests; run on these ledgers pending".
- Fix 2: "independent derivation" overstates; the maker is the 2-1 primary maker and knew the results. → Changed to "a different derivation, run by a different program", with independence limited to (a) no published input and (b) the comparison script committed before the results.

## Review received: Astra (20:07 JST), file `ASTRA_REVIEW_EXPERIMENT_2_2_EN_20261213.md`

- Part I (numbers, editorial): all numbers verified, including a full cross-tabulation and Figure 1 pixel checks. Editorial changes adopted: subtitle, definitions of x, y and the domains, the four zero-load cells, precise "different formulations" wording, Example 1 phrasing, figure caption, Py = 0 edge counts (18 + 18), residual numbers, setup-issue wording, full digests and the header-name note.
- Part II (self-review, no independent status): **the inverse-map claim was false without branch and T ≠ 0 conditions** (counterexample at zero load: (±L, 0) share [0:1] with T = 0; and b = 0, 0 < a < L − 1 gives T = ±a on [0:1]). The classifier already separates branches and leaves possible T = 0 undecided, so no count changes. Adopted: corrected Summary and §2, crossing-rule wording, `SINGULARITY` instead of "near a support", replay scope (49,152 + 18), "run time before observation replay", both time estimates.
- Optional post-run check (224 cells intersecting the two limiting-load circles, all undecided by both methods; 220 SINGULARITY, 4 SIGN): **re-checked by chat with 60-digit arithmetic, same result**; adopted, labelled as a post-run check.
- Note: the mathematical review (Muse) and the audit (chat) had both accepted "one projective point gives one position"; recorded in §7 and §9.

## Review received: Gemini (20:16 JST, relayed by the Judge; read draft v1)

- §7 placeholder: already filled (3023595).
- Figure 1 symmetry: 2-2 is exactly symmetric (checked by chat on all 4,096 cells); 2-1 is not exactly symmetric. → Sentence added to the caption.
- Range notation: figure title changed from "Range (2)" to "Range ②".
- Figure file name at packaging: to check when building the release.
- Not adopted: Gemini's reading of §9 as evidence that the method "makes computation faster". The note explicitly does not compare speed (different languages and workloads; the 2–8 h figure was an assumption-based estimate, not a measurement).

## Re-review received: Gemini (20:39 JST, final draft)

- All numbers re-checked and consistent (both ranges, the cross-table row and column sums, 224 = 114 + 114 − 4, 49,170 = 49,152 + 18, 176.19 s). No changes needed.
- Only point: the figure's relative path. Checked by chat: inside the package zip, `zenodo_2_2/note/GeoEnclosure_Experiment_2-2_EN.md` links to `../figure/figure_2_2_en.png`, which exists at `zenodo_2_2/figure/figure_2_2_en.png`. On the Zenodo page the note stands alone and the PNG is inside the figure zip, as for 2-1; no change.

## Review received: Dig (20:42 JST, relayed by the Judge), file `DIG_REVIEW_EXPERIMENT_2_2_20261213.md`

- All run records match (counts, times, 52 self-tests, 8,194 leaves, 49,170 observations, hashes, commits, times). Derivation steps checked as correct.
- Adopted: (1) "at most three closed charts" → "at most three chart–branch combinations"; (2) "Because no position search remains" (an untested causal claim) → "With this fixed-sector formulation"; (3) "28.2 s" → "the C++ rematch of 2-1 ... 28.2 s". Also applied to the Zenodo description and the JA reference.
