# Dependence Engine mentoring plan

Initial mentoring setup, September 2026.
Based on [Dependence Engine Master Context](Dependence_Engine_Master_Context.md), especially sections 1, 6, 8-11, 14, and 18.
This plan organizes the existing project into manageable work and leaves later choices conditional.

## How we will work

Yazan owns the project question, implementation decisions, evaluation, and interpretation.
The assistant provides explanations, focused readings, review, debugging guidance, experimental critique, and bounded implementation help.
Library use is welcome; understanding what the library computes matters.

We will keep one active assignment at a time.
Each assignment will specify its question, deliverable, necessary background, reading, and completion check.
The next assignment will depend on demonstrated understanding and the latest working output.
Existing skills can shorten or eliminate a step.
A missing skill gets a small exercise tied to the current problem.

When stuck, bring whatever you have: the goal, your attempt, expected behavior, actual behavior, and the point that feels unclear.
This is a useful format, not a requirement for receiving help.
We will reproduce programming problems through the actual command or workflow, inspect the smallest failing example, and change one thing at a time.
For mathematical problems, we will identify the exact unclear definition or inference and work through a concrete example.
Hints are a starting point, and a direct explanation or worked example is available when useful.
Afterward, Yazan should explain the result or solve a nearby variation to check understanding.

For research questions, we will state a hypothesis, what evidence could disprove it, and the smallest useful experiment.
I will challenge unsupported claims and distinguish implementation errors from limitations of a method.
Negative results and uncertainty belong in the record.

## Starting position (initial setup)

The inspected workspace contained only the master context before this mentoring setup.
At the initial setup, Yazan confirmed that nothing had been implemented yet.
Yazan reports being comfortable writing small Python scripts independently.
He has not yet implemented dot products, vector norms, or matrix multiplication in Python and wants room to work them out himself.
No Python refresher is assigned; use objectives and completion checks, then offer targeted help on request or when an attempt reveals a gap.
Yazan reports capacity for four hours per day until September 30, 2026.
Treat that as available capacity rather than an obligation to use every hour.
Availability once school starts remains to be reassessed.
The context reports MATH 208, MATH 300, MATH 394, and CSE 373 among completed courses; these are useful starting context, not a skills assessment.

The first assignment combined work units A and B into one deliverable: document vectors Yazan can inspect and explain.

## Current progress - September 27, 2026

**Assignment 1:** Completed, as reported by Yazan on September 19, 2026.
**Assignment 2:** Completed, as reported by Yazan on September 27, 2026.
The September 27 audit verified the 20-document neighbor CLI and basic cosine properties at commit `39d44a4`, while reproducing failures on smaller collections and zero vectors.
Learner hand calculations and interpretation notes have not been reviewed here.
**Assignment 3:** Active - validate the baseline and measure its usefulness.
Its correctness work addresses the audit findings before a small relevance pilot.
Later assignments remain provisional.

## Assignment documentation

Keep assignment instructions and results in the separate subproject documentation folders.
This plan holds mentoring principles, status, and links.

| Assignment | Status | Documentation |
|---|---|---|
| 1. Document vectors | Completed by report | [TF-IDF and file loading](sub-projects-documentation/01-sub-project-documentation/01-tf-idf-file-loader-documentation.md) |
| 2. Nearest neighbors | Completed by report; core run audited | [Cosine neighbors](sub-projects-documentation/01-sub-project-documentation/02-cosine-neighbors-documentation.md) |
| 3. Baseline validation | Active | [Assignment 3](sub-projects-documentation/01-sub-project-documentation/03-baseline-validation-documentation.md) |

See the [September 27 repository audit](sub-projects-documentation/01-sub-project-documentation/03-baseline-validation-audit.md) for findings, checks actually run, and evidence limits.

## Whole-project overview

| Subproject | Concrete outcome | When it becomes active |
|---|---|---|
| 1. Build an explainable baseline | About 20 local documents, TF-IDF vectors, cosine scores, five highest-scoring other documents per document. | Current milestone; start at the next unfinished step. |
| 2. Investigate usefulness | A clear intended relationship, examples of helpful and misleading rankings, and a small evaluation procedure appropriate to that use. | Once baseline output exists. |
| 3. Test one improvement | A reproducible comparison of the baseline and one change, with examples, an appropriate metric, and limitations. | When error analysis identifies a weakness worth testing. |
| 4. Choose a sustained direction | A useful tool, a precise research study, or separate bounded work toward both. | After results and interests justify the choice. |

Later possibilities stay attached to a reason to pursue them.
Embeddings are a possible comparison if lexical matching misses useful relationships.
A graph display is a possible interface if it helps someone explore the collection.
Graph structure, learned scores, and typed or directional relationships need a specific question and evaluation.
Scale work needs a measured bottleneck.
A business direction needs evidence from an actual use case and potential users.
These are branches, not a sequence of requirements.

At a research checkpoint, we will inspect relevant primary literature, distinguish reproduction from a proposed contribution, and define what our experiment can support.
We will choose papers for that question when it exists.

## Version 0 work units

### A. Load the documents

**Question:** Can a program preserve the identity and contents of each input document?

**Deliverable:** Read local plain-text or Markdown files and print each filename with a short preview and a character count.
Begin with three files to make inspection easy, then use about 20.
Use a small collection Yazan understands well enough to judge.

**Reading if needed:** Python's [pathlib documentation](https://docs.python.org/3/library/pathlib.html), specifically `Path.glob` and `Path.read_text`.

**Completion check:** Every intended file appears once, previews match the actual files, and Yazan can explain how filenames stay paired with their text.

### B. Represent the documents

**Question:** What information do word weights retain, and what information do they discard?

**Deliverable:** Compute TF-IDF for the collection and inspect the matrix dimensions, vocabulary, and largest weights in one document.
Use a shared vocabulary across documents.

**Reading:** Manning, Raghavan, and Schütze, *Introduction to Information Retrieval*, [section 6.2, Term frequency and weighting](https://nlp.stanford.edu/IR-book/html/htmledition/term-frequency-and-weighting-1.html), including its inverse-document-frequency and TF-IDF subsections.
Use the [scikit-learn TF-IDF guide](https://scikit-learn.org/stable/modules/feature_extraction.html#tfidf-term-weighting) when translating the idea into library behavior.

**Completion check:** Explain one row, one column, term frequency, and document frequency using the actual corpus.
The library and textbook can use different IDF conventions; record which convention the implementation uses before comparing hand calculations.

### C. Score and rank

**Question:** What does cosine similarity measure between these vectors?

**Deliverable:** Compute pairwise cosine scores and print the five highest-scoring other documents for each document.

**Reading:** *Introduction to Information Retrieval*, [section 6.3, The vector space model for scoring](https://nlp.stanford.edu/IR-book/html/htmledition/the-vector-space-model-for-scoring-1.html).
Consult the [cosine similarity API](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html) only as needed for implementation.

**Completion check:** Exclude the query by identity, sort by descending score, and make ties reproducible.
During the three-document exercise, return at most the two other documents.
Check a simple hand-calculated pair against the program.
For a small independent exercise, use x = (1, 1, 0) and y = (1, 0, 1), then predict what changes when x is multiplied by 3.
Try the vector operations independently before choosing a refresher.
When encountered, make empty text and zero-vector behavior explicit rather than interpreting arbitrary zero-score ties as meaningful recommendations.

### D. Explain and inspect

**Question:** Can Yazan explain the complete transformation and recognize its limits?

**Deliverable:** Run the CLI on about 20 documents, save its output, and annotate one plausible result and one surprising or ambiguous result.

**Completion check:** Explain the path from text to weights to cosine scores to neighbors, and distinguish a code error from a limitation of the representation.
Useful rankings are something to investigate; their absence does not mean the baseline failed to be implemented.
The output plus explanation completes Version 0.

## Progress, pacing, and support

At each check-in, review what ran, what Yazan can now explain, what remains unclear, and what the next smallest deliverable should be.
Until September 30, assignments can use up to the reported four-hour daily capacity, with breaks and flexibility.
After the first session, use actual progress to size the next assignment.
Reassess availability when school begins rather than carrying this capacity into the quarter.
During demanding school weeks, reduce or pause the assignment and leave a short restart note.

We can record dated observations in the project as work happens: question, attempt, result, interpretation, unresolved issue, next action, and relevant source.
Keep reported progress separate from output reviewed together.
No recurring check-in or notification has been scheduled by this setup.

The context's need for peers and human mentorship matters.
As concrete questions emerge, I can help prepare a short explanation or office-hours question and assess feedback afterward.
Current availability of any named program or person will need checking when relevant.

Throughout, keep topical similarity, agreement, prerequisite direction, probability, and statistical dependence distinct.
Let experiments determine which relationships deserve modeling.
