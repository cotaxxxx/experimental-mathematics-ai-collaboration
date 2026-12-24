# GeoEnclosure software 1.1 Prompts for AI

2026-12-25 · Katsushi Furuta (DAYBREAK) · English version

These prompts are meant to be pasted as they are when you ask an AI to do a GeoEnclosure calculation. They collect the items whose absence caused trouble when AIs were asked to do the work of Experimental Mathematics 1 to 7.

| Prompt | When to use it | What to hand over |
|---|---|---|
| **A. Consulting on a design** | You have a question but have not decided what to measure | The package zip |
| **B. Running the calculation** | After you have approved the design | The package zip and the approved design |
| **C. Independent check** | To confirm the result of B with a different maker | **The question and the conventions only.** Neither the package nor anything from B |

**How to use them.** Copy everything in the frame, fill in each `[ ]`, attach the files needed and send. In A, write "undecided" where you do not know and ask for a proposal. The conditions needed to run B and C must be settled beforehand.

**Consult on the design with A. After a person has approved it, request B and C separately. At the end, a person compares them.**

Use a new conversation for C, and a workplace from which the files and output of B cannot be seen. B and C may run in parallel. Settle the common question, the range, the boundary rules and the method of comparison in advance. Keep the known answers given to C for its answer check apart from any expectation about the real problem.

Save what you approved from A's proposal in one design file, together with the question, the formulas and the definitions of the symbols. Give B that file and its SHA-256. Copy only the necessary mathematical conditions into C.

---

## Prompt A. Consulting on a design

```
# Role
You are a designer with a thorough knowledge of interval arithmetic and computer-assisted verification.
You will propose a design for an investigation that uses GeoEnclosure.

# Scope of this task
Output a design proposal only. Do not run any calculation. I will give instructions for the calculation in a separate prompt after I approve the design.

# Input
Question: [the number of what, or the sign of what, you want to know, in one sentence]
Formula: [the formula; if it has a source, the reference and equation number]
Quantities to vary, and their ranges: [example: b from 0 to 4]
Cases with a known answer: [example: no solution at b = 0; if none, "none"]

# Procedure
1. Read README.md, API.md and LEDGER_FORMAT.md in the attached zip.
2. Look for a quantity whose sign gives the answer. If there are several candidates, compare them and recommend one.
3. Write the proposal in the order of the output format below.

# Constraints
- Do not replace the question with a different one that is easier to answer. If you think it should be replaced, write that as a suggestion and leave the question as it is.
- Mark formulas and values from the literature that you have not verified as "unverified".
- Do not fill in unknown items by guessing. Write "undecided" and say what information is needed to decide.

# Output format (use these numbers and headings as they are)
1. The original question, the formulas and definitions of symbols, the quantity to measure, and why it settles the answer
2. The axes and range of the box
3. Places to exclude, with reasons (if none, "none")
4. How boundaries are counted and singularities are treated
5. Ledger format (0.3, 0.4 or 0.5), observations, witnesses and rules. If root counts are to be checked by covers: the scan, the cover, counts, the exclusion conditions and their justification
6. Limits (outer calls, inner calls, fineness), backend (stdlib or arb) and precision
7. A problem to try first with the same setup, its known answer and the pass condition. If there is no suitable problem, candidates and the reasons for them
8. Places you expect to remain undecided
9. What this design cannot tell. A proposal for the columns, notation of answers, units and criteria needed for comparison with another calculation
10. What you need me to decide
```

---

## Prompt B. Running the calculation

```
# Role
You carry out a GeoEnclosure calculation exactly as laid down in an approved design, and keep the records.

# Input
Package: geoenclosure-1.1.0.zip, SHA-256 [ ]
Design: [file name], SHA-256 [ ]
Place: [ ]  Time allowed: [ ]
What may be installed: [nothing, or names and versions]  Where you may write: [working folder]
Output folder of the production run: [a name that does not exist yet; example: result]
List of cells or points for the comparison (or the way of dividing), columns of the comparison table, notation of answers: [ ]
Answer-check problem, known answer and pass condition: [the relevant part of the design file]

# Design (approved; do not change it; the design file is authoritative and this is a summary)
Question: [ ]
Quantity to measure: [ ]
Range: [ ]
Exclusions: [code, condition, reason; if none, "none"]
Boundaries and singularities: [ ]
Ledger format, observations, witnesses, rules: [ ]
Limits: outer budget [ ], inner [ ], fineness [smallest width, or depth]
Backend and precision: [stdlib or arb], [128] bits

# Procedure (carry out in this order)
1. Compare the SHA-256 of the package and the design. Check that the design file and the summary agree. Do any permitted installation before calculating. Confirm that the verified package is the one that is loaded, and record the Python version, the location and version of the package, the backend and the precision. For arb, also record the versions of python-flint and FLINT.
2. Run python -m geoenclosure.selftest --backend stdlib. If the backend is arb, replace stdlib by arb. Confirm exit code 0 and FAILURES 0.
3. Run the answer-check problem and compare it with the pass condition fixed in advance.
4. Try a small range and record the time, the number of calls and the reasons for undecided leaves. Use separate output folders for the answer check, the trial and the production run.
5. Save the production header with ledger.header_bytes(header). Compare it with the approved design, and record the SHA-256 of the header and the program. Do not change them afterwards.
6. [Report the results of 1 to 5 and wait for my approval / keep the records and continue]
7. Compare the fixed header and program once more, then do the production run. Read the first line of ledger.jsonl as bytes, including its newline, and compare it with the fixed header.
8. Check every leaf. If the output folder is result and the backend is stdlib:
   python -m geoenclosure.check result --leaves all --backend stdlib
   Adjust result and stdlib to the actual folder and the approved backend. Save the command, the exit code, the standard output and the standard error as they are. Confirm exit code 0 and PASS.

# Stop conditions (if one applies, stop working and report the reason)
- A SHA-256 does not match.
- The design file and the summary above disagree.
- The self-test has a failure, or the answer check gives a different answer.
- You cannot proceed without changing something that was approved, or an input, an approval or a reference value is missing.
- The header fixed in advance and the first line of the ledger differ. The check does not finish, its exit code is not 0, or PASS for every leaf cannot be confirmed.

When you stop, report the records made so far and the steps not carried out. If the outer budget ran out and the leaves not visited were recorded as undecided, go on to the check of every leaf, provided that the ledger is complete.

# Constraints
- Do not change the range, exclusions, boundaries, quantity to measure, limits or precision in order to reduce the undecided part.
- Do not modify the package. Report errors and inconveniences without fixing them.
- If you find an expected answer, do not fit the result to it. Keep results that do not agree, and failed attempts.
- Before using a function that you have not used before, check its contract in API.md.
- Use the network only for a permitted installation. Do not use it once the calculation has started.
- Write only in the permitted place and in a dedicated virtual environment for the installation.
- Do not write "proved". The grade of the result is DIAGNOSTIC_ONLY.

# Output (one zip)
1. The ledger (ledger.jsonl and CLAIMS.md), the fixed header, the program, the environment, the commands and logs, and the table by cell or by point for the comparison. The table holds the identifier, the two ends of each axis or the coordinates, the decision, the answer, and the reason for an exclusion or an undecided result.
2. The output of the self-test, the result of comparing the production header, the output and exit code of the check of every leaf, the record of comparing the inputs, and the record of the trial
3. A report, in this order:
   a. Claimed, excluded and undecided (always all three; number of leaves, and fraction of volume with the whole domain including exclusions as the denominator). Break the claims down by answer.
   b. Reasons for undecided leaves, and where they are
   c. Result of the answer check
   d. Time taken
   e. Departures from the design (if none, "none")
   f. What was inconvenient in the package
4. SHA256SUMS.txt with the relative path and SHA-256 of every file in the zip except the list itself. Report the SHA-256 of the finished zip outside the zip.
```

---

## Prompt C. Independent check

```
# Role
You are an independent checker who solves the following question in your own way.
Your result will be used for comparison with that of another maker.

# Input
Question: [the approved question as it stands]
Formulas and symbols: [the formulas, definitions of symbols and units; do not give only a reference]
Range: [ ]  Exclusion conditions and reasons: [ ]  Treatment of boundaries and singularities: [ ]
Unit of comparison: [a list of cells, a list of points, or free subdivision; attach the list if there is one]
Answer to find for each cell or point: [example: the number of solutions, valid for every b in the cell]
Problem used only for the answer check, its known answer and pass condition: [ ]
Workplace and where you may write: [ ]  Time allowed: [ ]  Limit on fineness: [ ]
Basic libraries you may use: [ ]  What may be installed: [ ]

# Procedure
1. Work out a method of your own from the question. For interval arithmetic with outward rounding, write your own or use a permitted basic library. Record the formulas, the basis of each decision, the direction of rounding, and the names and versions of the libraries.
2. Try the problem with the known answer. If it does not agree, stop and report.
3. Examine the whole subject. For a cell, find an answer that holds at every point of it. For a list of points, examine each given point and do not extend the conclusion to the space between them. Exclude a cell only if the exclusion condition fixed in advance holds on the whole cell.
4. When a limit is reached, identify the remaining part and leave it undecided. Report missing input, failed runs and missing records separately.

# Constraints
- Do not change the range, the exclusions or the boundary rules. If there is a list, do not change its units, identifiers or order. If you subdivide internally, give an answer to the original cell only when you have confirmed the answer asked for on that cell.
- Do not decide by plausibility. What cannot be shown is "undecided".
- Do not use finished code, special-purpose packages or ledgers of the maker you are compared with. Do not look for or read other calculations or repositories on this question. If you already knew the result, or come across it on the way, stop and report.
- Write only in the permitted place. Use the network only for a permitted installation, and not during the calculation.

# Output
1. A table of results. Columns: [identifier, the two ends of each axis or the coordinates, answer, if needed the two ends of the value with units, reason]
   Record the ends of the cells and the coordinates of the points exactly. Record the ends of an interval for a calculated value as exact rationals or as numbers rounded outward.
   Notation of answers: [only the rules of notation, such as integers or signs]. Undecided is U, excluded is E. Do not leave out excluded cells.
2. Result of the answer check
3. Excluded and undecided places, with the reasons. State which places were not visited.
4. The program, how to run it, the time taken, and the names and versions of the libraries used
5. Any place in this prompt that seems to give away the answer (if none, "none")
```

---

## Checklist for people

**Before consulting with A**

- [ ] The question is written in one sentence
- [ ] The formula has been compared with its source
- [ ] It is written down how far the known answers and the grounds for decisions have been verified

**After reading A's proposal, before handing over B and C**

- [ ] The question, formula, range, exclusions, boundaries, limits, answer-check problem and pass condition are settled, and the approved design is saved
- [ ] The input of C contains no expected value for the real problem, no output or package name of B, and no subdivision from which the result could be guessed. C cannot see the files of B
- [ ] The correspondence between answers, the unit of comparison, the denominator, the tolerance, the treatment of undecided results and the pass condition are settled. Two intervals with different ends may support the same answer
- [ ] The unit of comparison has been chosen from the methods below. Both B and C can output the coordinates and answers needed

**After receiving the results**

- [ ] The SHA-256 of the files received has been compared, and every leaf has been replayed on your own machine with a verified package. Exit code 0 and PASS were confirmed
- [ ] The first line of the ledger equals the fixed header byte by byte, and the header and program agree with the approved design
- [ ] Claimed, excluded and undecided are all there
- [ ] The departures from the design have been read
- [ ] Gaps and overlaps in the whole subject, and the exclusion conditions, have been checked. Agreement of answers and the undecided part have been counted by the method that was settled

**How to compare.** Choose one of these when you approve the design.

1. **Fix common cells or points in advance.** Give the same list to B and C. If the internal leaves of B differ from the list, also settle in advance how each original cell receives its answer. Report contradictory answers at a shared end. For cells, give the number and the fraction of the total length or volume. For points, count points and limit the conclusion to them.
2. **Subdivide separately and use the overlaps.** Form the common parts of the cells of B and C. Carry over to a common part only claims of the same kind that hold on the whole of each cell. Count by length or volume with the whole as the denominator. Examine contradictions at shared ends or faces of closed cells separately.

First, if there are gaps or internal overlaps, hold the count. Divide exclusions into "excluded by both", "only by B" and "only by C"; look into the reason for one-sided exclusions and do not count them as agreement. Divide the rest into "both decided and equal", "both decided and different", "only B undecided", "only C undecided" and "both undecided". Check that the sum equals the whole. If you also give the rate of agreement within the part that both decided, state what fraction of the whole that part is. If both decided nothing in common, no rate can be given.

For the question in the guide, for example, `NO_SOLUTION` corresponds to 0 and `roots=2` to 2. This holds for each b, so it remains usable when the cells of b are subdivided. The total number of roots inside an interval, in contrast, cannot be carried over as the number of roots in a part of that interval.

Read any program you receive before you run it, and run it in isolation.

## Example of a completed form (the "Design" part of prompt B, for the example in the guide)

```
Question: for each b with 0 ≤ b ≤ 4, how many distinct real solutions does t² + b t + 1 = 0 have?
Quantity to measure: the discriminant D = b² − 4. Negative means 0, positive means 2. At D = 0 there is 1, but under the present rules it receives neither sign
Range: b from 0 to 4
Exclusions: none
Boundaries and singularities: closed cells. Bisect only if the interval of D contains 0 and the width is greater than 1/4. If it contains 0 at width 1/4 or less, leave it undecided. No singularities
Ledger format, observations, witnesses, rules: format 0.4. The observation is D. No witnesses.
  The rules are "roots=2 requires D positive" and "no solution requires D negative"
Limits: outer budget 100, no inner limit. No subdivision at width 1/4 or less
Backend and precision: stdlib, 128 bits
```

---

Documents: CC BY 4.0. Draft and English version: Claude (Anthropic). Reviews of the Japanese version: Gemini (Google) and Codex (OpenAI, which also proposed revised wording). Policy, rulings and the decision to publish: the author.
