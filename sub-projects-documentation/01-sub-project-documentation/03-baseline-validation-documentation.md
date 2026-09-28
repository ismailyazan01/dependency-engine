# Assignment 3: validate the baseline and measure its usefulness

**Status:** Active, assigned September 27, 2026.
**Subproject:** 01 - Explainable baseline, with a small first evaluation after correctness checks pass.
**Starting point:** Assignment 2 reported complete; the September 27 audit verified the checked-in 20-document CLI and basic cosine properties.
The audit also reproduced failures on smaller collections and zero-vector documents.
See the [audit findings and evidence](03-baseline-validation-audit.md).

## Research question

Can I trust the pipeline when the input collection changes, and what fraction of its first five suggestions do I consider useful under an explicit rule?

The deliverable is a tested, reproducible baseline plus a small relevance pilot.
Keep the existing TF-IDF and cosine approach while addressing the verified failures.
The repairs are part of this assignment for you to implement and explain.

## Working session

Use one flexible four-hour work block.
If debugging takes longer, finish the correctness work first and carry the relevance pilot into the next block.
School starts September 30; reassess project time then instead of treating four hours per day as an ongoing commitment.

| Time | Work |
|---|---|
| 20 minutes | Read the focused references and choose input-handling behavior. |
| 40 minutes | Reproduce the two audit failures through the actual CLI in temporary fixture copies. |
| 75 minutes | Repair those paths and make the scoring code usable in tests without running the demo on import. |
| 15 minutes | Take a break. |
| 35 minutes | Run regression checks and record the command and results. |
| 35 minutes | If the correctness checks pass, run the three-query relevance pilot. |
| 20 minutes | Save the evidence and write a short interpretation note. |

## 1. Read only what this task needs

- Python [unittest basic example](https://docs.python.org/3/library/unittest.html#basic-example) and [assertAlmostEqual](https://docs.python.org/3/library/unittest.html#unittest.TestCase.assertAlmostEqual): write a small check with an expected outcome and compare floating-point values appropriately.
- Python [idiomatic use of __main__](https://docs.python.org/3/library/__main__.html#idiomatic-usage): distinguish importing functions from running a program.
- Before the relevance pilot, *Introduction to Information Retrieval*, [evaluation of ranked retrieval results](https://nlp.stanford.edu/IR-book/html/htmledition/evaluation-of-ranked-retrieval-results-1.html): read the passage introducing precision at k and its limitations.

Existing testing tools are fine; the standard library is sufficient for this assignment.
No new framework or model is required.

## 2. Reproduce before repairing

Run the current entry point from the repository root and keep the output as your reference:

```sh
python3 -B sub-projects/01-sub-project/02_cosine_neighbors/cosine_neighbors.py
```

Make temporary copies of the current `01-sub-project` folder for experiments so the original 20 documents remain unchanged.
Run the same entry point inside each copy with these corpus changes:

1. Keep only three ordinary documents with usable vocabulary.
2. Keep 20 files but make one empty.
3. Keep 20 nonempty files but give every file the text `alpha beta`.

For each case, record what you expected, what happened, and the smallest call path that explains the result.
The audit report provides observed errors and source locations if you need a hint.

## 3. Repair the behavior and explain your decisions

### Smaller collections

The scoring path should not depend on particular document indices chosen for an earlier demonstration.
Separate optional display examples from the reusable loading and scoring path.
Make a three-document collection produce at most two other neighbors per query.
Keep filename-to-row alignment intact when filtering or rearranging anything.

Provide a way to run a chosen fixture collection without repeatedly editing the production dataset.
A function argument or a small CLI option is sufficient; choose the simplest approach you can explain.

### Empty text and zero vectors

Write down the policy before implementing it.
You may deliberately skip unusable documents with named reasons, or reject the collection with an actionable message.
Either policy must handle the scenario deliberately without an unhandled traceback or invented similarity.
State how the policy affects the candidate count and the corpus used to compute IDF.

Investigate why the current unsmoothed IDF produces zero weights for a term present in every document.
Explain why a nonempty document can therefore become a zero vector.
Do not change the weighting convention merely to hide the failure; changing it would be a separate modeling decision.
For this assignment, preserve the current weighting convention and define behavior around its limits.

### Reusable functions

Importing the scoring module should expose its functions without reading the corpus or printing the entire demo.
Keep direct execution of the existing CLI working.
Make only the small structural changes needed to exercise the pipeline reliably.

## 4. Regression checks

Write runnable checks with explicit expected outcomes.
Keep fixture data separate from the main collection.

| Case | Required evidence |
|---|---|
| Original 20 documents | Five sorted, non-self neighbors per document; filenames remain aligned. |
| Three ordinary documents | Two other neighbors per document, with no indexing failure. |
| Zero or one document | Deliberate documented behavior, such as a clear message or empty neighbor result; no unhandled traceback. |
| Empty or punctuation-only text | The documented unusable-input policy applies and identifies the affected file. |
| All documents have the same vocabulary | The zero-vector policy applies; no fabricated claim that the cosine formula is defined. |
| A duplicate pair within a varied corpus | Distinct file identities remain eligible neighbors; their nonzero vectors have cosine approximately 1. |
| Tied scores | Repeated runs return the same ordering under your documented rule. |
| Hand-calculated vectors | Agreement within tolerance, symmetry, and invariance to positive rescaling. |
| Importing the scoring module | No corpus run and no printed demo. |

Include an end-to-end check of the real entry point in addition to checks of individual functions.
A unit test of the ranking function alone will not expose the loader's fixed-index problem.
Save one documented command that runs the regression checks.
Report the actual number of checks run and their outcomes.

## 5. Small relevance pilot, after correctness passes

Use the original 20-document collection.
Do not use the synthetic crash fixtures as a usefulness benchmark.

1. Write one sentence defining what a useful related document means for this pilot.
   Include one positive example and one borderline or negative example.
   You choose this definition; a score does not supply it.
2. Choose three query documents covering different parts of the collection before inspecting their new rankings.
3. For each query, judge the other 19 documents in filename order with scores hidden as far as practical.
   Record `query_filename`, `candidate_filename`, `relevant` (0 or 1), and a short reason.
   Mark uncertainty explicitly while judging; resolve it under the written rule or report the affected metric as pending.
4. Reveal the top-five results and calculate precision at 5 for each query.
5. Report the three values and their arithmetic mean, alongside one useful suggestion and one misleading or borderline suggestion.

This is 57 query-candidate judgments, not a large benchmark.
The same unordered pair can appear twice because each query has its own information need.
Do not infer statistical generalization, model improvement, or research novelty from this pilot.
Do not tune the method against these judgments during this assignment.
If the labels later guide changes, treat them as development examples rather than an untouched test set.

## Offline reference

The reading links need internet access unless you save them or have the book.
This summary is enough to continue the exercise offline; external readings are not bundled.

A regression check uses a known input and an expected outcome to catch a failure if it returns later.
A test fixture is a small, controlled collection prepared for such a check.
Use a numerical tolerance when comparing floating-point calculations.

Your current representation uses normalized term counts and IDF = ln(N / df).
When df = N, that term's IDF is zero.
A row containing only such terms has norm zero even if its source file contains text.
The cosine denominator is then zero, so the mathematical formula cannot supply a score for that row.

For a query with five returned and fully judged neighbors:

```text
precision_at_5 = relevant_neighbors_among_the_first_five / 5
mean_precision_at_5 = sum(the_three_query_values) / 3
```

Keep the cutoff fixed at five for this pilot.
Do not silently drop uncertain judgments or reduce the denominator.
If fewer than five results are available, record the returned count and the policy, and keep this pilot's P@5 pending until its stated conditions hold.
Precision at 5 ignores ordering within those five and says nothing about relevant documents outside them.
It also depends on whether the collection contains five useful candidates in the first place.

## What to save and bring back

Keep the assignment instructions in this documentation folder and your Python changes in the existing implementation folders.
Avoid copying the whole pipeline into a second implementation just to complete the assignment.
Put new checks in `sub-projects/01-sub-project/03_baseline_validation/`, or reuse an existing test location if you establish one.
This is a suggested location for your future work, not a folder already implemented by the mentor.

Create a sibling `03-baseline-validation-results.md` containing:

- The command and result for each regression scenario, including the failures you reproduced before fixing them.
- Your small-corpus, zero-vector, and tie-handling policies.
- The Python version and exact commands needed to reproduce the baseline and checks.
- Links to saved output and the 57-row relevance file, if the pilot is complete.
- The relevance rule, selected queries, per-query P@5, mean P@5, and limitations.
- One next question supported by an observed failure or ambiguous result.

You are done when another person can reproduce passing checks, you can explain both original failure causes, and the pilot results and limitations are recorded.
If correctness work remains blocked, keep the assignment in progress and record the blocker before attempting the pilot.
No minimum precision score is required to complete the assignment.
A weak score is useful evidence for choosing the next experiment.
