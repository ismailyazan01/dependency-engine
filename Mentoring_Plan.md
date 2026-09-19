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

## Current progress - September 19, 2026

**Assignment 1:** Completed, as reported by Yazan on September 19, 2026.
The code and results have not yet been reviewed in this mentoring conversation.
**Assignment 2:** Active; see [Second session: find and explain each document's nearest neighbors](#second-session-find-and-explain-each-documents-nearest-neighbors).
This assignment covers work units C and D and is intended to complete the Version 0 baseline.
Later assignments remain provisional.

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

## First session: document vectors you can explain

**Status:** Completed, as reported by Yazan on September 19, 2026.

**Research question:** What information about these documents does a TF-IDF representation capture, and what does it miss?

Use the available four-hour block as a flexible cap.
The following allocation is a suggestion, not a deadline for completing each step.

| Time | Work |
|---|---|
| 60 minutes | Choose about 20 short text or Markdown documents you understand and implement loading, testing first on three files. |
| 45 minutes | Read IIR section 6.2, including IDF and TF-IDF; work out term frequency and document frequency for a word in three of your documents. |
| 15 minutes | Take a break. |
| 90 minutes | Compute TF-IDF, inspect the matrix dimensions and vocabulary, and print the five highest-weight terms in three documents, or all retained terms if fewer than five. |
| 30 minutes | Check filename-to-row alignment, explain the output, and prepare a short check-in. |

Before computing anything, choose two documents you expect to be related and a third you expect to be less related.
Write one sentence explaining that expectation.
This prediction is for later comparison with the rankings, not a benchmark or an approved definition of relatedness.

Return the script or partial attempt, its output or error, and your explanation of a matrix row, a matrix column, term frequency, and document frequency.
Record a surprising term weight or a question you cannot yet answer.
Also name one relationship the representation could miss.
If setup or a concept consumes the block, stop with the smallest reproducible blocker and bring it back.
An unsuccessful attempt is enough material for our next mentoring exchange.

Given Yazan's reported Python comfort, the file-reading reference is optional lookup material.
Section 6.3 follows when starting cosine scoring in the next assignment.
Reading should end with an explanation, calculation, implementation, or experiment that uses it.

## Second session: find and explain each document's nearest neighbors

**Status:** Active assignment 2, assigned September 19, 2026.

**Research question:** Does similarity in this vector representation match the relationships I expected between my documents?

**Deliverable:** Extend the existing TF-IDF program so that, for each document, it prints the five highest-scoring other documents and their cosine similarities.
Use the approximately 20-document collection from assignment 1.
The working output and your explanation complete the Version 0 baseline.

Use roughly one four-hour session, with flexibility if a concept needs more time.

| Time | Work |
|---|---|
| 45 minutes | Read section 6.3 and calculate cosine similarities for the small vectors below. |
| 90 minutes | Implement pairwise scoring and ranked neighbor output. |
| 15 minutes | Take a break. |
| 45 minutes | Check correctness, including self-exclusion, duplicate documents, and zero vectors. |
| 45 minutes | Inspect three documents' results and write an interpretation note. |

### 1. Read and calculate

Read Manning, Raghavan, and Schütze, *Introduction to Information Retrieval*, [section 6.3, The vector space model for scoring](https://nlp.stanford.edu/IR-book/html/htmledition/the-vector-space-model-for-scoring-1.html), including its subsections on dot products, queries as vectors, and computing vector scores.
Focus on dot products, normalization, and cosine similarity.

Before coding, use these vectors:

```text
x = (1, 1, 0)
y = (1, 0, 1)
z = (0, 0, 1)
```

Calculate cosine similarity for x and y, then for x and z.
Predict what happens to the first result when you replace x with 3x, then verify your prediction.
Keep your calculations to compare with the program.

### 2. Implement scoring and ranking

Using the TF-IDF vectors from assignment 1:

- Compute the document-by-document similarity matrix.
- Print five neighbors per document, with filenames and scores.
- Exclude the query document by its identity.
- Sort by descending score, with a consistent rule for ties.
- Return fewer neighbors when fewer than five other documents exist.

Choose the implementation yourself.
You may use [scikit-learn's cosine similarity function](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html).
Compare its result on your small vectors with your hand calculations.
If using your own implementation, make the same comparison.

### 3. Take a break

Step away for about 15 minutes.

### 4. Check correctness

Verify that:

- Your hand calculations and program agree within numerical tolerance.
- Similarity is symmetric.
- Every nonzero vector has self-similarity approximately 1.
- No document appears in its own neighbor list.
- Two distinct files with identical nonempty contents remain eligible neighbors.
- Empty or zero-vector documents receive explicit handling without crashes or misleading recommendations.

Decide and document the zero-vector policy.
Consider what happens to the cosine formula when a norm is zero.
Do not treat arbitrary rankings among tied zero scores as evidence of meaningful relatedness.

### 5. Interpret the results

Choose three documents and inspect their neighbors.
Write a short note covering:

- One result that matches your expectations.
- One surprising or ambiguous result.
- Which shared terms might explain those rankings.
- One relationship that TF-IDF could miss.

Use your predictions from assignment 1 if you recorded them.
Keep unexpected results visible before changing the method.

### Offline reference

The linked readings require internet access unless you have saved them locally or have the book.
This short reference is included so you can continue the calculation and implementation while offline.
No copies of the external readings are bundled with this plan.

For vectors x and y with d coordinates:

```text
dot(x, y) = sum(x[k] * y[k] for k = 1, ..., d)
norm(x) = sqrt(sum(x[k] ** 2 for k = 1, ..., d))
cosine(x, y) = dot(x, y) / (norm(x) * norm(y))
```

The cosine formula above requires both norms to be nonzero.
Normalizing a nonzero vector means dividing each coordinate by its norm.
For unit-normalized vectors, cosine similarity equals their dot product.

If X has one document per row, n documents, and v vocabulary terms, then X has shape n by v.
The pairwise similarity matrix S has shape n by n, with S[i, j] comparing documents i and j.
When every row of X has unit norm, S = X X^T, where X^T is the transpose of X.
Check your actual normalization settings before using that shortcut.

Use the packages already available in your environment, or implement the small calculation yourself.
If you cannot access the reading offline, record that it remains unread and use this reference to attempt the work.

### Completion check and next check-in

Bring back your code, saved neighbor output, hand calculations, and interpretation note.
You are finished when the program works and you can explain how the vectors become rankings, why normalization matters, and why a cosine score of 0.8 does not mean an 80% probability of relatedness.
If a concept or implementation issue consumes the work block, bring back your partial attempt and the smallest reproducible blocker.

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
