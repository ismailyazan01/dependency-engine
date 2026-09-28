## Second session: find and explain each document's nearest neighbors

**Status:** Completed, as reported by Yazan on September 27, 2026; originally assigned September 19, 2026.
The September 27 audit verified the 20-document CLI and basic numerical checks; remaining input-handling issues are assigned in [Assignment 3](03-baseline-validation-documentation.md).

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
