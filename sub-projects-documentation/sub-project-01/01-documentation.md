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
