# Dependence Engine quick repository audit - September 27, 2026

## Scope and evidence

Repository: [ismailyazan01/dependency-engine](https://github.com/ismailyazan01/dependency-engine), private, default branch `main`.
GitHub's live `main` and the clean local checkout both pointed to `39d44a4876449f6f142860281fbefa1d7cc340fc` at the audit start.
The tracked tree contained two Python implementation files, 20 corpus documents, the master context, mentoring plan, assignment documents, a prior HTML mentoring page, and a tracked Python bytecode file.

This was a bounded review of the baseline implementation, documentation layout, and recent GitHub checks.
It was not a security, dependency, authorship, or research-novelty audit.
No repository Python code or corpus files were modified by the audit.

The actual neighbor CLI was run using Python 3.14.6 with `-B` to avoid writing bytecode.
The five variant runs used disposable copies of the subproject and the same entry point.
A one-off local harness also checked numerical properties and import behavior.
These are audit checks, not an existing committed test suite.

## Findings

### [P2] Fixed demonstration indices crash smaller collections

**Confidence:** High; reproduced through the CLI.
**Source:** [tf_idf_file_loader.py, lines 121-123](../../sub-projects/01-sub-project/01_tf_idf_file_loader/tf_idf_file_loader.py#L121-L123), indexing at line 84.

`method_calls(False)` still computes highest-weight examples for rows `[1, 3, 19]` even when printing is disabled.
The neighbor CLI calls this function before scoring.
Reducing the fixture to three documents or one document causes `IndexError: list index out of range`.
Consequently, the documented small-collection behavior cannot be reached through the actual program.

**Fix direction:** Separate optional demonstration output from the loader's returned data and define zero/one-document handling deliberately.
**Regression:** Run the real entry point with three usable documents and expect two neighbors per document; separately exercise zero and one document under the documented policy.

### [P2] A single zero vector aborts the whole neighbor run

**Confidence:** High; reproduced through the CLI.
**Sources:** [cosine_neighbors.py, lines 23-28](../../sub-projects/01-sub-project/02_cosine_neighbors/cosine_neighbors.py#L23-L28) and [the unsmoothed IDF, line 32](../../sub-projects/01-sub-project/01_tf_idf_file_loader/tf_idf_file_loader.py#L32).

With 20 files retained, making one file empty causes `TypeError: Vectors must contain non-zero numbers.` and prevents all neighbor output.
Making all 20 nonempty files contain `alpha beta` causes the same error because every IDF becomes ln(20/20) = 0.
This is not evidence that the selected IDF formula is incorrect; zero vectors are a valid outcome that needs an explicit input policy.

**Fix direction:** Identify and handle unusable rows or reject the corpus with a clear filename-specific explanation, preserving document identity and the stated weighting convention.
**Regression:** Test an empty file, punctuation-only text, and a nonempty same-vocabulary collection; do not manufacture cosine values where the denominator is zero.
Only the empty-file and same-vocabulary variants were run in this audit; punctuation-only text is a proposed additional regression.

### [P3] Importing the scoring module executes the complete demo

**Confidence:** High; observed locally.
**Source:** [cosine_neighbors.py, line 75](../../sub-projects/01-sub-project/02_cosine_neighbors/cosine_neighbors.py#L75).

The unconditional `method_calls_two()` call reads the corpus and prints 163 lines when the module is imported.
This couples tests or reuse of the numerical functions to the demo's data and side effects.

**Fix direction:** Keep execution behind an entry-point guard while leaving the functions importable.
**Regression:** Importing the module should not run the corpus or print the demo; direct CLI execution should still work.

## What was run

| Scenario | Observed result |
|---|---|
| Checked-in 20 documents | Exit 0; TF-IDF matrix 20 by 572; five descending, non-self neighbors for each document. |
| Three-document fixture | Exit 1; fixed-row IndexError in the loader. |
| One-document fixture | Exit 1; fixed-row IndexError before cosine scoring. |
| Twenty documents, one emptied | Exit 1; zero-vector TypeError. |
| Twenty nonempty files all containing `alpha beta` | Exit 1; zero-vector TypeError. |
| Original corpus plus one duplicate file | Exit 0; 21 documents; reciprocal duplicate neighbors have cosine approximately 1; five sorted, non-self neighbors each. |

Additional checks passed: x/y cosine of 0.5 for x=(1,1,0), y=(1,0,1); x/z cosine of 0 for z=(0,0,1); positive scale invariance; symmetry and unit diagonal on the nonzero corpus; and stable input-index ordering of tied scores.
Because the loader sorts filenames, its index-based tie order is reproducible for the same filenames and corpus.

Example observed output: `01_derivatives.md` ranked `02_gradient_descent.txt` first at approximately 0.09480, while `03_sourdough.md` ranked `17_bread_fermentation.md` first at approximately 0.16688.
These are observed scores, not judgments of retrieval quality.

To reproduce the original run from the repository root:

```sh
python3 -B sub-projects/01-sub-project/02_cosine_neighbors/cosine_neighbors.py
```

For variants, copy `sub-projects/01-sub-project` to a temporary directory, change only the copied `01_tf_idf_file_loader/txt_md_files_folder`, and execute the copied `02_cosine_neighbors/cosine_neighbors.py`.
Do not modify the original corpus to reproduce these findings.
The machine-readable [audit summary](03-baseline-validation-audit-summary.json) records the six CLI outcomes and additional checks.

## Repository and documentation observations

- No tracked automated test suite, README, or GitHub Actions workflow was found in the inspected commit.
  The live recent Actions query returned an empty list, so no hosted passing-check evidence is available from it.
- A generated `__pycache__/tf_idf_file_loader.cpython-314.pyc` is tracked; `.gitignore` currently only excludes `.DS_Store`.
  This is a repository hygiene issue, not evidence of a scoring defect.
  Removing the tracked cache and ignoring future bytecode is a small later cleanup; the audit did not modify it.
- The mentoring plan still linked Assignment 2 to a removed in-file heading, and the separated Assignment 2 document still said active.
  This documentation update fixes the navigation, records reported completion, and links the new Assignment 3 while preserving the separate-file layout.
- No saved learner hand calculations, interpretation write-up, or regression results were found among the tracked files.
  Their completion is user-reported; this audit verifies program behavior rather than independent authorship or all learning outcomes.

## Mentoring consequence

Record Assignment 2 as completed by report, with the 20-document baseline and specified numerical checks verified locally.
Keep the two runtime failures visible and use [Assignment 3](03-baseline-validation-documentation.md) to close them before the small usefulness pilot.
Embeddings, graph models, infrastructure, and broader benchmark design remain deferred.
