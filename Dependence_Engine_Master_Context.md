# Dependence Engine — Master Project Context

> **Portable handoff for an independent agent**  
> **Context snapshot:** September 2026; compiled September 12, 2026.  
> **Owner:** Yazan Ismail.  
> **Current emphasis:** Build and understand the smallest working baseline. Do not expand the roadmap before it exists.

This document consolidates the supplied project conversation, relevant background carried into that conversation, and four uploaded University of Washington course catalogs. It includes school, coursework, work-schedule constraints, and mentorship context. It replaces the earlier, partially inconsistent summaries: **the final request explicitly restores school/coursework to the handoff.**

This is a context record, not a claim that all discussed features were approved, implemented, or validated. It intentionally preserves the difference between the original ambition, earlier assistant suggestions, the latest narrowed scope, and accomplishments actually reported.

## Contents

1. [Read this first](#1-read-this-first)
2. [Evidence, source boundaries, and terminology](#2-evidence-source-boundaries-and-terminology)
3. [Yazan's background and goals](#3-yazans-background-and-goals)
4. [Project concept and original mathematical question](#4-project-concept-and-original-mathematical-question)
5. [Mathematical distinctions to preserve](#5-mathematical-distinctions-to-preserve)
6. [Version 0: current scope and actual status](#6-version-0-current-scope-and-actual-status)
7. [Possible later extensions — parked, not requirements](#7-possible-later-extensions--parked-not-requirements)
8. [Evaluation and research approach](#8-evaluation-and-research-approach)
9. [Reading, learning, and the overplanning problem](#9-reading-learning-and-the-overplanning-problem)
10. [How AI should assist](#10-how-ai-should-assist)
11. [School, work, and sustainable scheduling](#11-school-work-and-sustainable-scheduling)
12. [Existing UW coursework plan and latest ratings](#12-existing-uw-coursework-plan-and-latest-ratings)
13. [Additional coursework: findings and enrollment caveats](#13-additional-coursework-findings-and-enrollment-caveats)
14. [Community, faculty, and mentorship](#14-community-faculty-and-mentorship)
15. [Prior art, competition, and business uncertainty](#15-prior-art-competition-and-business-uncertainty)
16. [Career outcomes and honest resume positioning](#16-career-outcomes-and-honest-resume-positioning)
17. [Decision history and superseded guidance](#17-decision-history-and-superseded-guidance)
18. [Open questions and instructions for the next agent](#18-open-questions-and-instructions-for-the-next-agent)
19. [Appendix A — Complete resource inventory](#appendix-a--complete-resource-inventory)
20. [Appendix B — Additional undergraduate course ratings](#appendix-b--additional-undergraduate-course-ratings)
21. [Appendix C — Graduate and advanced course ratings](#appendix-c--graduate-and-advanced-course-ratings)
22. [Appendix D — Source register and research pointers](#appendix-d--source-register-and-research-pointers)

---

## 1. Read this first

### The project in one paragraph

Yazan wants to infer **weighted relationships among documents**, represented as a graph. The inspiration is an Obsidian-like knowledge graph, except that connections need not be authored manually: every pair can conceptually receive a relatedness score in `[0, 1]`. Text documents are the initial object type. This is first a learning-and-building project, with possible later product, business, or research outcomes. None of those later outcomes has been established.

### The current executable goal

> **Load approximately 20 documents, compute TF-IDF representations and cosine similarities, and print each document's five highest-scoring other documents. A command-line interface is sufficient.**

This is the controlling Version 0 scope. A graph visualization, embedding-model comparison, database, human-labeled benchmark, learned scoring model, or GNN is **not** required to finish it.

### What has actually been reported

| Item | Status in the supplied discussion |
|---|---|
| Project idea and motivation | Described extensively by Yazan. |
| Initial text-document scope | Established in the working context. |
| Small TF-IDF/cosine baseline target | Established as the immediate milestone. |
| Repository, code, or working program | **No implementation progress reported.** |
| Actual corpus or document source | Not specified. |
| Human-labeled dataset | Proposed, but no collection reported. |
| Baseline scores or measured improvement | None reported. |
| Users, customers, or revenue | None reported for this project. |
| Formal collaborators or faculty supervision | None established. |
| Proven research novelty | Not established. |

“Not reported” does not prove something does not exist outside the conversation. **Ask what currently runs before assigning the next task.**

### The most important working constraint

Yazan explicitly recognized that research, textbook comparison, and roadmap expansion were beginning to feel like substitutes for doing the project. He said the roadmap was already comprehensive and more than he needed.

> **No more roadmap expansion until Version 0 exists.**

The extensive material below is retained so another agent understands the history. It is not permission to reopen every branch.

---

## 2. Evidence, source boundaries, and terminology

Use these distinctions when interpreting this file:

- **User context / decision:** Something Yazan stated about his goals, circumstances, concerns, or intended project.
- **Catalog-supported:** Course content or prerequisites explicitly present in the uploaded UW PDFs.
- **Recommendation:** Earlier assistant advice; not automatically a user commitment.
- **Exploratory:** A possible future method or direction discussed without being selected.
- **Hypothetical:** An illustrative timeline, result, business outcome, or resume claim—not an accomplishment.
- **Unreported:** The conversation does not establish the current state.
- **Superseded:** Earlier advice that should not control the next action.

### Source boundaries

The primary basis is the supplied conversation. The four UW catalogs are fully represented in the source context and support the course descriptions reproduced here. External books, products, faculty pages, and enrollment-policy pages were discussed in earlier responses; **this handoff does not independently reverify their current availability, policies, prices, or research claims**.

Portable catalog references use identifiers such as `UW-MATH p. 6, L195–201`. These refer to the uploaded PDF and the parsed line numbering supplied with it. The filenames and source URLs are in Appendix D. The reader does not need access to ChatGPT-specific citation identifiers to understand the provenance.

Course ratings are **subjective project-fit assessments from the latest course review**, not UW ratings, admissions advice, or measurements of course quality. A high rating does not establish enrollment eligibility, degree applicability, or a reason to add another class.

### How to handle inconsistencies

Where the conversation evolved, follow the latest explicit scope and preserve earlier suggestions as history. Do not silently convert:

- a suggested feature into a requirement;
- an illustrative metric into a measured result;
- a possible research relationship into an established mentorship;
- a shopping-cart item into a purchased book;
- a course recommendation into an enrolled course;
- a similarity score into a probability or statistical-dependence estimate.

---

## 3. Yazan's background and goals

### Relevant background

Yazan Ismail is pursuing a B.S. in Mathematics at the University of Washington. Background carried into the project discussion gives an expected graduation of **June 2028** and an interest in **Summer 2027 software/ML-aligned internships**. Those are planning facts, not guarantees about future dates or opportunities.

Previously reported completed coursework:

`MATH 124, 125, 126, 207, 208, 224, 300, 394; CSE 373.`

He is interested in software engineering and ML, especially machine learning engineering, deep learning, graph ML, and potentially AI research. These are interests under consideration, not established areas of expertise.

He has discussed Python programming and algorithms and wants to become capable of explaining and debugging what he builds. Python is a natural implementation language in the discussion, but no definitive repository, package stack, deployment target, or architecture has been selected here.

### Why ownership matters

Relevant prior-project context: Valet Pass was a heavily AI-assisted deployed demonstration, and Yazan expressed concern about whether he could fairly represent the engineering as his own without sufficient understanding. The Dependence Engine is an opportunity to build with stronger personal ownership of problem formulation, implementation, testing, and interpretation.

This does **not** mean he must avoid AI or reimplement every library. It means the end product should be something he can defend technically, not simply operate after an agent generated it.

### What he wants from this project

The discussion identified several possible sources of value:

- A useful tool for exploring relationships among documents.
- Genuine learning through a sustained technical problem rather than disconnected tutorials.
- A portfolio artifact supported by working code and evidence.
- A possible entry point into mentored undergraduate research.
- A possible business if a real use case and demand emerge.

The learning and portfolio goals do not depend on being the first person to create a similarity graph. Commercial and research claims require separate evidence.

---

## 4. Project concept and original mathematical question

### Original question

Yazan initially asked how to compare the similarity or relatedness of **multiple objects**, and whether correlation only applies to two things.

The discussion separated three questions:

1. **Pairwise comparisons across a collection:** construct an `n × n` similarity or correlation matrix.
2. **Global structure:** study clusters, latent dimensions, or network organization derived from those comparisons.
3. **Genuine joint statistical dependence:** investigate relationships among several random variables that need not be visible pairwise.

The project currently begins with the first question. The others are intellectual directions, not baseline prerequisites.

### Core mathematical representation

Let the documents be

\[
D_1, D_2, \ldots, D_n.
\]

Represent the system conceptually as

\[
G=(V,E,W),\qquad w_{ij}=f(D_i,D_j).
\]

Initially, the edge score is intended to lie in `[0, 1]`. A symmetric scoring function produces an undirected relationship model:

\[
w_{ij}=w_{ji}.
\]

For distinct pairs in a complete undirected graph,

\[
|E|=\binom{n}{2}=\frac{n(n-1)}2.
\]

The graph is a representation of the scores. Producing and inspecting ranked neighbors is already enough to begin testing the central idea without drawing the graph.

### Representing documents as vectors

The initial computational approach discussed is

\[
D_i\longmapsto x_i\in\mathbb{R}^d.
\]

The immediate baseline uses TF-IDF. A pretrained embedding model was proposed as a later comparison.

Cosine similarity was the main starting score:

\[
s_{ij}=\frac{x_i^\top x_j}{\|x_i\|\,\|x_j\|}.
\]

If the rows of a matrix `X` are unit-normalized document vectors, the pairwise cosine matrix can be written as

\[
S=XX^\top.
\]

Earlier matrix illustrations placed `1` on the diagonal to represent self-similarity. **No explicit self-loop policy was selected for a later graph implementation.** Regardless of that convention, the top-five result must exclude the query document itself.

### What “0” and “1” do not settle

The original informal interpretation was “0 means unrelated; 1 means strongly related.” That is an aspiration for interpreting the output, not a validated semantic scale. The meaning of intermediate scores still depends on the representation, scoring function, corpus, and task.

Earlier advice proposed converting embedding cosine scores using

\[
w_{ij}=\frac{s_{ij}+1}{2}.
\]

That was a possible range transformation, **not a selected calibration method**. By the formula, a cosine score of zero becomes `0.5`; the transformation itself does not establish that this means moderate relatedness or 50% probability.

---

## 5. Mathematical distinctions to preserve

### 5.1 Similarity is not statistical dependence

A fixed document represented as a vector is not automatically a random variable with a specified sampling distribution. A cosine score between two document vectors is therefore not, merely by its construction, a mutual-information estimate or proof of statistical dependence.

The project name **Dependence Engine** should not be used as evidence that a statistical-dependence model has been defined.

Earlier discussions of mutual information among topics such as neural networks, backpropagation, and deep learning were conceptual motivation. They did not specify random variables, observations, or an estimation procedure.

### 5.2 A number in `[0, 1]` is not automatically a probability

A possible later probabilistic formulation would define an event such as

\[
Y_{ij}=1
\quad\text{when a human judges a pair related under a stated rule}.
\]

One could then model

\[
P(Y_{ij}=1\mid D_i,D_j,G).
\]

The label definition, training data, generalization, and calibration would matter. A weighted average of similarity signals, or a model output called a probability, does not establish reliable probabilistic interpretation by itself.

### 5.3 Relatedness is not agreement

Two documents can be highly related in topic while making opposite claims. The discussion used statements about smoking and cancer as an illustration: adding negation can reverse the claim while retaining almost all the words and subject matter.

Consequently, semantic similarity, agreement, support, and contradiction are distinct possible relationships. The first version does not need to solve them all.

### 5.4 Symmetric similarity is not directional prerequisite dependence

“Document A and document B discuss similar material” can be symmetric.

“Understanding B requires understanding A” is directional. The discussion used calculus, the chain rule, and backpropagation as an example of conceptual prerequisites.

Directional edge types are a possible future extension. No prerequisite-labeling procedure or directed scoring model has been implemented or selected.

### 5.5 Direct scores and graph-derived scores are different

A proposed distinction was

\[
w_{ij}^{\text{direct}}
\quad\text{versus}\quad
w_{ij}^{\text{global}}.
\]

The first compares the documents directly. The second uses the rest of the graph, perhaps through paths, neighborhoods, or random walks.

Strong A–B and B–C relationships do not automatically prove a strong direct A–C relationship. The graph may add useful information, or may propagate artifacts from a poor initial score. Improvement has to be tested.

Earlier numerical path examples were illustrations, not measured results or validated cosine-similarity matrices.

### 5.6 Pairwise information can miss a joint relationship

The original discussion used an XOR example. Let `A` and `B` be independent fair bits and let

\[
C=A\oplus B.
\]

Each pair is independent, while the three variables are not mutually independent: knowing `A` and `B` determines `C`.

Total correlation was introduced through

\[
TC(X_1,\ldots,X_n)
=\sum_iH(X_i)-H(X_1,\ldots,X_n),
\]

or comparison of the joint distribution with the product of marginals. This belongs to a probabilistic setting, not automatically to a collection of document vectors.

The term “multivariate mutual information” was used loosely in an early answer. **Do not treat total correlation and interaction information as interchangeable names for a single quantity.** Preserve the specific definition whenever one becomes relevant.

### 5.7 The broader mathematical map

The conversation explored the following areas. These are retained as an index of ideas, not a syllabus to finish before coding.

| Area | Concepts discussed | Why it came up |
|---|---|---|
| Vector geometry | Dot products, norms, Euclidean/Manhattan distance, cosine, Mahalanobis distance | Comparing representations of objects. |
| Other pairwise similarities | Pearson correlation, Jaccard similarity | Different data types and meanings of similarity. |
| Multivariate statistics | Covariance matrices, multivariate normal distributions, PCA, factor analysis, canonical/partial correlation | Understanding multidimensional observations and shared structure. |
| Unsupervised structure | Hierarchical clustering, k-means, spectral clustering, multidimensional scaling, correspondence and Procrustes analysis | Organizing a collection rather than assigning isolated pair scores. |
| Information theory | Entropy, joint/conditional entropy, MI, conditional MI, KL divergence, total correlation, interaction information | Expressing information and statistical relationships under an explicit probability model. |
| Dependence and distribution comparisons | Distance correlation, maximal correlation, copulas, HSIC, MMD, energy distance | Alternative questions about dependence or differences between distributions; not interchangeable document-similarity functions. |
| Kernels | Implicit feature maps, inner-product kernels, kernel PCA | Learning/computing relationships in transformed spaces. |
| Geometry and representation | Metric spaces, manifold learning, Isomap, locally linear embedding, diffusion maps | Whether useful structure is lower-dimensional than the raw representation. |
| Optimal transport | Wasserstein distances and transport ideas | Comparing distributions rather than just individual vectors. |
| Network mathematics | Adjacency and degree matrices, Laplacians, paths, random walks, centrality, PageRank, communities, diffusion | Using the organization induced by edge weights. |
| High-dimensional theory | Concentration, random vectors/matrices, low-rank approximation, Johnson–Lindenstrauss ideas | Understanding geometry and approximation at large dimension. |
| Learned representations | Metric learning, contrastive/triplet objectives, Siamese networks, node embeddings, GNNs | Potentially learning useful representations or edge scores. |

No claim has been established that every field in this table will ultimately be needed.

---

## 6. Version 0: current scope and actual status

### The controlling milestone

**Approximately 20 documents → TF-IDF → cosine similarities → top five other documents for each document.**

The expected result is a small program Yazan can run, inspect, explain, and debug. The output can be plain text. It should reveal whether the representation and ranking behave sensibly enough to support the next question.

### In scope

| Component | Current intention |
|---|---|
| Inputs | A small local collection of text documents. Plain text or Markdown was discussed; no precise corpus or format contract is settled. |
| Representation | TF-IDF. |
| Pair scoring | Cosine similarity. |
| Result | Five highest-scoring **other** documents per document. |
| Interface | CLI/text output is sufficient. |
| Understanding | Yazan should be able to explain the main data transformations and inspect surprising results. |

### Not required for Version 0

A graph visualization, web application, database, vector database, PDF-ingestion framework, embedding API integration, custom neural model, formal label collection, graph diffusion, multiple edge types, GNN, billing, or production deployment.

These were discussed at various points, but allowing them to block the small baseline would contradict the latest working constraint.

### Not yet decided or reported

No repository name/URL, existing file layout, chosen dependencies, input dataset, serialization format, tokenizer configuration, threshold, tie-breaking convention, model provider, cloud target, or licensing decision is established in the discussion.

The implementation may encounter ordinary details such as empty inputs, zero-vector behavior, and stable ordering. Resolve them when necessary for the small task; do not turn them into an architecture-planning exercise before attempting it.

### Important scope history

Earlier advice called a much larger package “Version 0” or the “September MVP”: two baselines, graph visualization, a labeled benchmark, and a research-platform write-up. Another earlier answer suggested starting with about 200 documents and embeddings.

**Those are not the current completion criteria.** The later 20-document TF-IDF/CLI milestone deliberately reduced the scope.

The September aim can still be summarized as “a working baseline and initial evidence,” but the first deliverable is the small executable baseline. No one should infer that a benchmark of hundreds of labels is necessary before that counts as progress.

---

## 7. Possible later extensions — parked, not requirements

### Baseline comparisons and richer edge features

Once the current baseline exists, previously discussed experiments include comparing TF-IDF with pretrained document embeddings and then possibly combining lexical and semantic signals.

Other proposed signals included shared entities, topic overlap, explicit citations, temporal relationships, document structure, logical relationships, contradiction, and prerequisite dependence.

The general exploratory form was

\[
r_{ij}=
\begin{bmatrix}
s_{\text{semantic}} & s_{\text{lexical}} & s_{\text{entity}} &
s_{\text{topic}} & s_{\text{citation}} & \cdots
\end{bmatrix}^{\top},
\qquad w_{ij}=f(r_{ij}).
\]

A weighted average was proposed as an initial combination, with a learned `f_theta` as a later option. No features, coefficients, targets, or loss functions have been selected. Causal or logical labels should not be inferred merely from a topic-similarity score.

### Multiple graph layers

One possible representation was a separate matrix for each relationship type:

\[
W^{(\text{semantic})},\quad W^{(\text{prerequisite})},\quad
W^{(\text{contradiction})},\quad W^{(\text{citation})}.
\]

A displayed scalar might summarize selected layers, while the engine preserves their distinctions. This is a potential multilayer/typed relationship model, not a necessary redesign of the initial graph.

### Using graph structure

For nonnegative weighted relationships, the earlier discussion introduced a degree/strength matrix and graph Laplacian:

\[
\Delta_{ii}=\sum_j w_{ij},\qquad L=\Delta-W.
\]

It also proposed row-normalized transitions of the form

\[
P_{ij}=\frac{w_{ij}}{\sum_k w_{ik}}
\]

for random-walk reasoning where the denominator is nonzero. The notation `Delta` here distinguishes the degree matrix from document names; earlier messages used `D` for both.

Possible questions concerned stationary behavior, indirect connections, communities, spectral structure, and diffusion. These are mathematical tools to investigate, not evidence that propagating existing scores will improve human-relevant results.

### Graph ML

Hamilton, graph-ML courses, node embeddings, message passing, heterogeneous/knowledge graphs, link prediction, edge regression, and graph structure learning were discussed as advanced possibilities.

The conceptual extension was

\[
f(D_i,D_j)\longrightarrow f(D_i,D_j,G,\mathcal C),
\]

where `C` denotes relevant surrounding context.

The phrase “link prediction” is only an analogy for part of the ambition: when every pair already has a conceptual edge, the task may instead be predicting its weight or type. A GNN is not required merely because the output is a graph.

### Scale

The earlier discussion highlighted quadratic growth:

| Documents | Distinct undirected pairs |
|---:|---:|
| 20 | 190 |
| 1,000 | 499,500 |
| 10,000 | 49,995,000 |
| 100,000 | 4,999,950,000 |
| 1,000,000 | 499,999,500,000 |

Proposed later tools included top-k sparsification, approximate nearest neighbors, HNSW, locality-sensitive hashing, vector indexes, batching, caching, incremental updates, and on-demand pair scores. Conceptually defining every pair does not require materializing all of them at scale.

**There is no reported scale problem with the current 20-document milestone.** Do not introduce distributed systems or ANN infrastructure preemptively.

---

## 8. Evaluation and research approach

### The governing question

> What useful relationship does the simplest baseline miss, and what evidence would show that a change helps?

Yazan wants to understand the problem, not just attach fashionable methods to it. The recommended research loop was:

`question → hypothesis → baseline → experiment → measurement → error analysis → next hypothesis`.

### Human judgments

A small human-labeled evaluation set was proposed. Earlier suggestions varied from 100–300 to about 500 document pairs. These were rough suggestions at different scopes, not a collected dataset or fixed requirement.

An illustrative ordinal scale was `0 = unrelated` through `4 = essentially the same concept`. It was not finalized. Such a scale may capture similarity more readily than prerequisite dependence or contradiction, so the labeling task needs an explicit definition before claims are made about what the model predicts.

Multiple label dimensions were also proposed, but should not be assumed necessary for the first evaluation.

### Metrics discussed

| Question | Candidate measures mentioned |
|---|---|
| Do scores agree with ordered human judgments? | Spearman correlation. |
| Are the top results useful? | Precision@k, Recall@k, nDCG; retrieval evaluation also prompted discussion of MAP. |
| Can a model distinguish a specified binary relation? | ROC-AUC and other classification evaluation. |
| Are probability predictions reliable? | Calibration evaluation, if a probabilistic target has actually been defined. |
| Is the system practical? | Latency, memory use, and incremental-update cost. |

Choose measures that fit the question. This is not a requirement to implement a metric suite before the first baseline.

### Experiments proposed

The previous discussion suggested ablations such as comparing:

`embedding-only → + lexical signal → + entity signal → + graph signal → learned combination`.

This is an example experimental structure, not a prescribed sequence. A more complex model that does not improve a meaningful outcome need not be retained.

Training/validation/test methodology, generalization, sampling, confidence intervals, model selection, and statistical uncertainty were identified as skills to develop. No actual split strategy, statistical test, or benchmark design was approved.

### Numbers that must not be repeated as achievements

Earlier examples used values such as:

- correlation with human ratings rising from `0.61` to `0.79`;
- a hypothetical ablation table progressing from `0.61` to `0.82`;
- nDCG examples of `0.64`, `0.71`, and `0.79`;
- an illustrative `8.4%` improvement.

**All were invented examples of how to describe evidence. None came from the Dependence Engine.**

Likewise, earlier numerical “worth it” scores such as 9/10 for learning or portfolio value were advisory opinions, not forecasts of success.

---

## 9. Reading, learning, and the overplanning problem

### What changed

The conversation expanded from two probability books to a large interdisciplinary bookshelf and an extensive undergraduate/graduate course survey. Yazan then said:

> “I feel like I’m tricking my brain into thinking I’m doing actual work in the project by doing all of this research beforehand. The roadmap is already comprehensive and more than I need.”

This concern should govern assistance more strongly than the existence of the long lists in this file.

### The current learning rule

> **Attempt → identify a specific gap → study → apply and test.**

Examples from the discussion: investigate dot products or normalization when a similarity calculation is unclear; consult information-retrieval material when representations or ranking are unclear; study network concepts when there is an actual graph question.

Theory and reading are valuable. The distinction is between genuine learning and repeatedly postponing implementation while optimizing the plan. Do not turn “build first” into “never study deeply,” or shame Yazan for wanting mathematical understanding.

### Active references

| Resource | Role now |
|---|---|
| Manning, Raghavan & Schütze, *Introduction to Information Retrieval* | Main reference for document representation, TF-IDF, cosine/vector-space retrieval, and evaluation. |
| Bill Jacob, *Linear Functions and Matrix Theory* | Adequate current linear-algebra reference/refresher; choosing a different book is not a blocker. |
| Mark Newman, *Networks*, preferably the previously recommended second edition | Reference for weighted graphs and network questions when needed; not required to finish the CLI baseline. |

No purchase or ownership of these particular books should be assumed from a recommendation or shopping-cart listing.

### Reading/building split

Earlier advice proposed roughly 60% building / 40% reading generally, and 70% building / 30% reading during the September push. These were heuristics, not user commitments or empirically optimized allocations.

The more important rule is that project-directed reading should address a real question and return to an implementation, calculation, or experiment. It is not necessary to complete several textbooks before attempting the baseline.

The complete prior bookshelf, including why recommendations changed, is preserved in Appendix A so it need not be reconstructed.

---

## 10. How AI should assist

### Ownership to preserve

Yazan should own the problem definition, meaning of relatedness, major design choices, evaluation, and interpretation of results. He should be able to explain what the system does and why.

A useful earlier rule was:

> AI can help write a module when Yazan can explain what it should do, why it exists, and how to test it.

This is a learning guideline, not a ban on library use or an obligation to type every loop personally.

### Appropriate assistance

Use small explanations, debugging help, test design, review of his attempts, and bounded implementation help. Earlier discussion also allowed AI assistance with repetitive infrastructure, parsing, serialization, refactoring, documentation, and eventually interface scaffolding—but those tasks should only appear when the current scope needs them.

### Avoid

Do not respond to a small question by delivering a large unexplained codebase, a new multi-agent architecture, or another complete curriculum. Do not have AI decide what the target relationship means and then present it as Yazan's scientific contribution.

Help him distinguish:

- understanding an algorithm from having run a package;
- a result from an expectation;
- a library integration from training a model;
- an engineered product from a demonstrated research advance.

---

## 11. School, work, and sustainable scheduling

### User-provided schedule

- Work: **Monday–Friday, 2:30–11:00 p.m.** The project conversation refers to his Boeing employment; the specific shift hours are the operative constraint.
- Work is deliberately separate from the school/project part of his life. It constrains time but is not meant to become the intellectual center of the project.
- School starts **September 30, 2026**.
- Upcoming courses: **MATH 327 with Ebru Bekyel** and **MATH 407 with Dan Mikulincer**.

The “19 days before school” framing was given on September 11. Do not keep repeating 19 days as though it were a rolling current fact.

Class meeting times, commuting time, sleep schedule, exam dates, and actual available study blocks were not established. No calendar schedule or reminder was created in the conversation.

### Earlier recommended workload — not commitments

| Period | Earlier project-time suggestion |
|---|---|
| Before September 30 | About 10–15 hours/week, subject to actual availability. |
| Normal school quarter | About 6–8 hours/week, as an adjustable ceiling/default rather than a minimum. |
| Exam periods | About 0–3 hours/week. |
| Finals | Potentially zero project hours. |
| School breaks | Possibly 12–20 hours/week if sustainable and enjoyable. |

An illustrative weekly arrangement used two short weekday sessions and a weekend work block, sometimes with a review session. It was not a confirmed schedule.

### Principle

Work has fixed hours and school has deadlines. The project is the elastic commitment. Do not let an expanding feature list displace essential coursework, rest, or the social contact that helps sustain the project.

School and the project can reinforce each other without every class becoming an immediate implementation requirement. The next quarter's analysis course develops rigorous reasoning; optimization can provide later modeling connections. The course plan itself need not be redesigned whenever another project-related topic is discovered.

### Timeline estimates in the earlier conversation

| Hypothetical stage | Earlier estimate | How to interpret it now |
|---|---|---|
| Basic similarity prototype | 1–3 weekends | Informal estimate; no measured progress or reliable personal velocity was available. |
| More complete MVP | 4–8 weeks | Referred to a larger scope than the current Version 0. |
| Substantial ML project | 3–6 months | Assumed accumulated implementation and experiments, not guaranteed skills or deliverables. |
| Research-oriented development | 6–18+ months | A possible long-running direction, not a promise of novelty, publication, or a business. |

Yazan's “18 months and it becomes a business” scenario was explicitly hypothetical. Starting in September 2026 puts that scenario around March 2028. An earlier calculation of `7 hours/week × 78 weeks ≈ 546 hours` illustrated possible cumulative effort, not a forecast of mastery or a committed budget.

The recommended decision framework was to invest in the next bounded period, inspect evidence, and then decide whether to continue—not to commit several years before seeing a working result.

---

## 12. Existing UW coursework plan and latest ratings

### Planned list supplied by Yazan

`MATH 327, 407, 408, 395, 396, 491, 492, 424, 425, 426, 318, 464`, subsequently adding **CSE 417** to the relevance review.

These are the courses to treat as the existing plan discussed here. Additional courses in the appendices are **suggestions/findings**, not automatically additions to this list. Earlier degree-planning context emphasized minimizing unnecessary course load.

### Latest rating scale

The final course review revised some earlier overly generous scores:

- **9–10:** directly central to an identified part of the project.
- **7–8.5:** strong support or relevant to a plausible extension.
- **5–6.5:** mainly foundational or dependent on a specialized research direction.

A lower project-specific rating does not make a course unimportant for the degree or for mathematical development.

| Course | Latest rating | Project connection | Catalog evidence |
|---|---:|---|---|
| **MATH 318 — Advanced Linear Algebra Tools and Applications** | **10/10** | Eigenstructure, nonnegative/symmetric/PSD matrices, SVD, spectral graph theory, rankings, regression, PCA. Strongest direct mathematical match. | UW-MATH p. 6, L195–201. |
| **CSE 417 — Algorithms and Computational Complexity** | **9/10** | Efficient graph/string algorithms; time/space complexity and computational limits. Complements the mathematics with algorithm design. | UW-CSE p. 9, L301–305. |
| **MATH 408 — Nonlinear Optimization** | **9/10** | Constrained/unconstrained optimization, convexity, Lagrange multipliers, Kuhn–Tucker conditions, quadratic programming. | UW-MATH p. 9, L333–337. |
| **MATH 395 — Probability II** | **9/10** | Joint/conditional distributions, conditional expectations, covariance/correlation, transformations, CLT, Chernoff and Jensen inequalities. | UW-MATH p. 8, L273–279. |
| **MATH 396 — Finite Markov Chains and Monte-Carlo Methods** | **9/10** | Stationary distributions, spectral analysis, convergence, sampling, and random-walk-based extensions. | UW-MATH p. 8, L281–288. |
| **MATH 464 — Numerical Analysis I** | **8.5/10** | Approximation, linear systems, iterative methods, and responsible numerical computation. | UW-MATH pp. 12–13, L453–462. |
| **MATH 407 — Linear Optimization** | **7.5/10** | Linear programming, modeling, simplex, games, and duality. | UW-MATH p. 9, L327–331. |
| **MATH 491 — Introduction to Stochastic Processes I** | **7.5/10** | Random walks, Markov chains, Poisson/branching processes and broader stochastic models; some project-facing overlap with 396. | UW-MATH p. 13, L474–478. |
| **MATH 425 — Fundamental Concepts of Analysis** | **7.5/10** | Metric spaces, completeness/compactness, continuity and multivariable derivatives; foundations for geometry and optimization. | UW-MATH p. 11, L381–387. |
| **MATH 426 — Fundamental Concepts of Analysis** | **6.5/10** | Lebesgue measure/integration and convergence theorems; preparation for advanced probability and theory. | UW-MATH p. 11, L389–394. |
| **MATH 424 — Fundamental Concepts of Analysis** | **6/10** | Rigorous differentiation/integration, function sequences and uniform convergence. | UW-MATH p. 10, L369–375. |
| **MATH 327 — Introductory Real Analysis I** | **6/10** | Number systems, sequences, convergence, continuity and rigorous reasoning. | UW-MATH p. 6, L203–208. |
| **MATH 492 — Introduction to Stochastic Processes II** | **6/10** | Continuous-time processes, Brownian motion and diffusion; relevant mainly to a more specialized direction. | UW-MATH p. 13, L480–486. |

### Important revision

Earlier answers rated MATH 395/396 at 10, 408 at 9.5, 491 at 9, 492 at 8.5, and several analysis courses more highly. The later review lowered several of these to distinguish **immediate/likely utility from theoretical relevance**. Do not present the first table as the final comparative ranking.

### Key prerequisite facts already supported

CSE 417 explicitly lists **CSE 373**, which Yazan reports completing. MATH 318 requires at least 2.7 in MATH 208 or its listed alternative; a completed course alone does not establish the required grade. MATH 408 requires MATH 327/334 and MATH 407/464 at the listed minimum grades. [UW-CSE p. 9, L301–305; UW-MATH p. 6, L195–201; p. 9, L333–337.]

The project does not require these courses to be finished before Version 0.

---

## 13. Additional coursework: findings and enrollment caveats

The latest catalog review concluded that the largest unfilled areas were **statistical modeling and evaluation, practical ML, NLP, and data systems**, rather than still more broad mathematical theory.

### Most important additional route identified

**STAT 391 — Quantitative Introductory Statistics for Data Science** was recommended as the first additional course to investigate. It covers likelihood, maximum-likelihood/Bayesian estimation, regression, classification, clustering, PCA, validation, testing, and implementation. MATH 394 is an explicitly accepted prerequisite. [UW-STAT p. 4, L135–141.]

It also provides a listed prerequisite route to:

- **STAT 435:** statistical ML;
- **STAT 441:** multivariate methods, together with MATH 208;
- **STAT 403:** resampling inference.

These are catalog prerequisite connections, not guarantees of seats or degree credit. [UW-STAT p. 5, L172–177; p. 7, L237–249.]

### The earlier prioritization, preserved as advice

| Priority | Earlier recommendation |
|---|---|
| Keep in the existing plan | CSE 417. |
| First new course to investigate | STAT 391. |
| Choose an ML route rather than blindly accumulate overlap | CSE 416 or STAT 435. |
| Strong specialist addition | STAT 441. |
| Choose based on an actual implementation bottleneck | CSE 414 for data systems or AMATH 482 for computational data analysis. |
| Possible later advanced target | CSE 547 / STAT 548. |

**This was not a decision to add six courses.** It is now parked with the rest of the roadmap until Yazan explicitly revisits academic planning.

### Enrollment and overlap caveats

1. **CSE access:** The earlier assistant reported that Allen School guidance listed CSE 374, 412, 414, 415, 416, and 417 as non-major options. It also reported restrictions on academic-year majors-only enrollment and a separate graduate petition process. These administrative findings were not reverified for this handoff; check the official non-major options page when planning enrollment.
2. **CSE 454:** Its catalog content was a 10/10 match to the project, but an earlier check of the preliminary 2026–27 teaching schedule found no populated offering quarter. Do not assume it will be taught merely because it is in the catalog.
3. **Tentative schedule:** The same earlier check reported CSE 417 in winter and CSE 416 in winter/spring. Treat these as historical, tentative findings—not live schedule data.
4. **CSE 416 prerequisites:** MATH 394 meets a listed statistics alternative, but one of the specified programming prerequisites is also required. Do not silently infer that requirement from unrelated experience. [UW-CSE p. 8, L289–296.]
5. **AMATH 482 prerequisites:** AMATH 301 plus a listed linear-algebra alternative are required in the catalog. AMATH 483 instead requires AMATH 481, which is substantially about numerical differential equations. [UW-AMATH p. 3, L84–104.]
6. **Overlapping choices:** Compare actual syllabi before accumulating CSE 416, STAT 435, and CSE 446. CSE 412, CSE 442, and STAT 451 explicitly list overlap. Cross-listed courses such as CSE 416/STAT 416 and CSE 547/STAT 548 are not two independent additions.
7. **Unclear catalog division:** MATH 464/465 and STAT 341/342 have substantially repeated descriptions in the PDFs. The sources do not establish exactly how those sequences divide the material.
8. **Variable topics:** CSE 493/599, MATH 480, and AMATH 490/590 cannot be assigned fixed graph-ML or information-theory coverage without a specific offering syllabus.

The full set of additional ratings is retained in Appendices B and C. None should trigger a new course-ranking exercise during baseline implementation.

---

## 14. Community, faculty, and mentorship

### User concern

Yazan worries that doing school and the project alone will become lonely and make it harder to continue. Finding people to talk to is therefore part of sustainability, not merely professional networking.

### The social structure previously suggested

The advice was to build a small circle of peers for regular conversation, occasional access to a professor/TA/graduate student for deeper feedback, and eventually perhaps one genuine mentor relationship.

An illustrative target was **2–4 people** who know what he is working on. They do not need to be collaborators or work on the same project. A study or discussion connection can be valuable without a shared codebase.

Professors should not be expected to provide the day-to-day social environment or be responsible for sustaining motivation. The recommendation was to avoid prematurely recruiting cofounders or creating ownership obligations before the problem is clear—not to avoid collaboration altogether.

### Dan Mikulincer — upcoming MATH 407 instructor

Yazan supplied Mikulincer's homepage and publication list. The pasted profile states that his interests span **high-dimensional geometry, probability, statistics, information theory, and connections to data science and learning theory**, with particular interest in normal approximations and dimension-free phenomena.

The profile also described his UW appointment, MIT postdoctoral work, Weizmann Ph.D. with Ronen Eldan, earlier mathematics/computer-science and cognitive-neuroscience study, and a Microsoft Research AI visit hosted by Sébastien Bubeck. These are source-derived biographical details from the pasted page, not independently checked here.

The recommendation evolved: initially the connection was framed mainly through optimization because he teaches MATH 407. After seeing the research profile, the stronger potential fit was identified as **mathematical formulation, high-dimensional geometry, probability, information, and geometric graphs**.

Representative papers from the user-supplied list:

| Paper | Connection discussed | Boundary |
|---|---|---|
| *Community detection and percolation of information in a geometric setting* | Community structure and information in a graph generated from geometry. | Adjacent theory, not a ready-made document-scoring algorithm. |
| *Information and dimensionality of anisotropic random geometric graphs* | What graph relationships can reveal about underlying high-dimensional geometry. | A document-similarity graph is not automatically an instance of the paper's random model. |
| *Non-asymptotic approximations of neural networks by Gaussian processes* | Probability and approximation in learning theory. | Advanced background; not necessary for Version 0. |
| *Size and depth of monotone neural networks: interpolation and approximation* | Neural-network theory and representation questions. | Not evidence that neural networks are required for this project. |
| *How to trap a gradient flow* | Optimization and its limits. | A possible later mathematical connection. |
| *Time Lower Bounds for the Metropolis Process and Simulated Annealing* | Stochastic algorithms and computational behavior. | Relevant only if those methods become part of a concrete question. |
| *The Benefits of Temporal Correlations: SGD Learns k-Juntas from Random Walks Efficiently* | Temporal dependence, random walks and learning. | Listed as a 2026 preprint by the user; status not reverified here. |

Earlier statements that he might be “one of the best people at UW” were enthusiastic fit judgments, **not a verified ranking or a prediction of his availability**. He is a potential contact; no mentorship, supervision, research meeting, or collaboration has been established.

### Ebru Bekyel — upcoming MATH 327 instructor

Yazan reported finding little research information beyond number theory. Do not infer from that limited information that she cannot be helpful.

The suggested relationship was mathematical development: proof writing, learning analysis, reading advanced mathematics, and academic guidance. Project-domain specialization is not required for a valuable instructor relationship. Her availability and research fit were not independently established.

### How to approach faculty

Earlier advice was to participate genuinely in the courses and use office hours appropriately, then introduce the project briefly. Ask for a small amount of advice or a referral around a concrete question, rather than immediately requesting supervision of an “ML startup.”

An appropriate **proposed, unsent** introduction at the currently reported stage would be:

> I'm starting a small project that represents documents as a weighted graph. My first step is a TF-IDF/cosine baseline, and I'm interested in understanding what the resulting weights can and cannot mean. I noticed your work on high-dimensional geometry and geometric graphs. Once I have a concrete result or question, would this be a reasonable topic to ask you about in office hours?

Do not use later-stage drafts claiming working embeddings, a benchmark, or improvements unless Yazan actually has those results.

A later question about undergraduate research could be framed as whether the problem might fit a mentored project, with the professor or someone better suited. A referral, a conceptual correction, or a suggested paper can be valuable even without formal supervision.

### UW communities and programs previously identified

| Resource | Purpose discussed | Status |
|---|---|---|
| Office of Undergraduate Research advising | Finding mentors, refining goals, communicating about research. | Suggested; no appointment reported. |
| Research Café | Meeting students interested in or doing research. | Suggested; no attendance reported. |
| WDRP — Washington Directed Reading Program | Graduate-student mentorship around a quarter-long reading topic. | Possible future fit; no application or placement. |
| WXML — Washington Experimental Mathematics Lab | Team-based mathematical exploration/research. | Possible community; no participation established. |
| eScience Institute Data Science Office Hours | Feedback on concrete data-science/ML/software questions. | Suggested; no consultation reported. |
| MODE Lab / adjacent CSE–Statistics communities | Identifying related research interests and people. | A research pointer, not a promised opportunity. |
| Seminars and reading groups | Repeated contact around shared technical interests. | No specific group selected. |

The uploaded catalogs also list **MATH 399, STAT 499, AMATH 499, and CSE 498** as undergraduate research or reading/research possibilities. Their existence does not guarantee that the Dependence Engine can receive credit or that Yazan qualifies. [UW-MATH pp. 8–9, L299–304; UW-STAT p. 9, L313–314; UW-AMATH p. 4, L116–117; UW-CSE p. 17, L613–614.]

---

## 15. Prior art, competition, and business uncertainty

### What was established at the concept level

The conversation did **not** treat “embed documents, compare pairs, draw a weighted graph” as a new invention. The initial prototype is a baseline and learning artifact, not a novelty claim.

Earlier responses identified the following adjacent systems. Descriptions below record what was reported then; current functionality and commercial status were not independently rechecked for this file.

| System | Reported overlap |
|---|---|
| Smart Connections | Related-note discovery using semantic representations and scores. |
| Smart Related Notes | Reportedly combines semantic similarity and an existing link graph. |
| Smart Graph | Reportedly creates a semantic map of an Obsidian vault. |
| Anamnesis | Reportedly embeds notes and constructs a nearest-neighbor semantic graph. |
| Connected Papers | Similarity-oriented academic-paper graphs using citation-related signals. |
| ResearchRabbit | Discovery through research-paper/citation networks. |
| Microsoft GraphRAG | Graph-based representations and retrieval over text; not identical to a dense document-similarity graph. |
| LightRAG | Graph-assisted retrieval; related but not identical to the proposed product. |

The earlier answer also repeated self-reported performance/download claims for some tools. Those are **not validated evidence of the Dependence Engine's market, competitors' current scale, or Yazan's potential advantage**, so no such numbers are relied on here.

### What could make continuing worthwhile

The recommended distinction was among:

- **Learning value:** Can Yazan build, explain, and improve a real system?
- **Practical value:** Does it solve a concrete problem for a person or workflow?
- **Research value:** Is there a precise question, relevant prior literature, and credible new evidence or method?
- **Business value:** Is there demand sufficient to support an actual product?

A technically interesting system need not become a business to be worthwhile. Conversely, adding relationship types, graph context, or a GNN does not by itself establish research novelty or customer demand.

### Fear of being beaten to the idea

Yazan asked what happens if someone launches a competing system after he spends years working. The earlier advice was not to make a multi-year commitment contingent on being first. Build short, inspectable increments and use existing systems or methods as baselines where appropriate.

Competition can supply useful comparisons. It does not guarantee that this particular business opportunity remains attractive. No product-market fit, target customer segment, pricing, distribution channel, moat, or legal/IP strategy has been selected.

The name “Dependence Engine” was liked as a broad conceptual description. No trademark, domain, or business-name availability research was established.

---

## 16. Career outcomes and honest resume positioning

### Conditional skills discussed

The following are possible outcomes **only to the extent that the corresponding work is actually done and understood**:

| Area | Skills the project could exercise |
|---|---|
| Software engineering | Python, modular design, interfaces/APIs, tests, debugging, profiling, persistence, deployment, CI/CD and observability. |
| Information retrieval | TF-IDF, lexical retrieval, embeddings, ranking, hybrid retrieval, reranking, nearest-neighbor search and evaluation. |
| NLP/representation learning | Tokenization/chunking, document embeddings, entity/relation extraction, bi-encoders/cross-encoders, contrastive or metric learning. |
| Probability and statistics | Defining targets, estimation, sampling, evaluation uncertainty, regression/classification, calibration and experimental design. |
| Linear/numerical algebra | Inner products, norms, matrices, SVD/PCA, eigenstructure, approximations, numerical stability. |
| Graph methods | Weighted/directed representations, walks, centrality, communities, Laplacians, diffusion, and possibly graph representations. |
| ML methodology | Baselines, losses, data splits, regularization, model selection, ablations, generalization and error analysis. |
| ML/retrieval systems | Indexes, caching, batching, incremental computation, inference serving, latency/accuracy/memory trade-offs. |
| Research practice | Literature positioning, hypotheses, reproducible experiments, negative results and defensible claims. |
| Product work | User conversations, onboarding, prioritization, usability, privacy/security, support, retention and pricing if a product actually exists. |

A working TF-IDF prototype does not imply expertise in all these areas. Eighteen months of elapsed time does not automatically confer them either.

### Opportunities discussed

Possible narratives included software engineer, backend engineer, search/retrieval engineer, ML engineer, NLP-oriented engineer, knowledge-graph engineer, ML infrastructure engineer, and—if the work becomes sufficiently rigorous—research-oriented opportunities.

The project might also help initiate a discussion about undergraduate research, an independent study, a poster/workshop submission, or graduate-school preparation. None is a promised outcome. Applied scientist and research scientist roles were mentioned as interests/possible directions, not roles for which this project alone establishes qualification.

### Resume principle

Use evidence appropriate to the actual stage:

- A personal project belongs under projects or relevant technical experience.
- A real operating business can support a founder role.
- An ML-engineering description should reflect actual modeling/engineering responsibility, not just an embedding API call.

Do not borrow speculative features or invented performance numbers from this conversation.

**Illustrative future bullet structures — placeholders, not current claims:**

> Built a document-retrieval prototype that computes TF-IDF/cosine rankings over [N] documents and returns the top [k] related items.
>
> Designed a [clearly defined] human-judged evaluation set with [N] examples and compared [named methods] using [appropriate metric].
>
> Improved [metric] from [baseline value] to [measured value] on [evaluation setup], with [relevant uncertainty or validation details].
>
> Deployed [actual system] for [actual users/workload], achieving [measured latency, cost, or reliability outcome].

Delete any bullet whose underlying work has not happened. Real user adoption and technical validation are separate kinds of evidence; one does not automatically prove the other.

---

## 17. Decision history and superseded guidance

| Stage | What happened | What the next agent should retain |
|---|---|---|
| Initial mathematical exploration | Asked about relating n objects rather than two; discussed matrices, clustering, and multivariate dependence. | The distinction between object similarity and random-variable dependence. |
| Probability-book question | Two introductory probability books were found insufficient for the whole interdisciplinary topic. | Probability is useful but not the sole subject; this is not a reason to finish a large curriculum first. |
| Project definition | Yazan described inferred `[0,1]` weights among all vertices, inspired by Obsidian. | This is the original vision. |
| Feature expansion | Assistant proposed multiple signals, directional/typed edges, diffusion, learned weights, graph ML and scale infrastructure. | All exploratory; not an accepted mandatory architecture. |
| Resource refinement | Axler/numerical LA, graph theory, network science and graph ML books were compared. | Keep the inventory; do not restart selection. |
| Credibility concerns | User raised an Amazon rating for the edited GNN book and Pachter's critique of Barabási. | Newman became the primary network reference; Hamilton plus Ma–Tang preferred for graph ML. Do not infer universal unreliability from a rating/blog. |
| Worth/time/AI discussion | Explored competition, possible value, AI ownership, experiments and rough timelines. | Learning value can exist without novelty; outcomes and times were hypothetical. |
| Work/school integration | User supplied shift, school start, two instructors and coursework. | Project time is elastic; coursework is not a new prerequisite to begin. |
| September shopping discussion | A 12-book cart was reduced in advice to Manning/Newman, Hamilton optional. | No purchase confirmed; later scope reduction further reduced what must be read now. |
| Community discussion | User worried about loneliness; peers, faculty and UW programs were suggested. | Social sustainability is a real user concern, not an optional networking afterthought. |
| Faculty research context | User supplied Mikulincer's research profile. | His theoretical research is more relevant than merely his teaching optimization; availability unknown. |
| Coursework review | Added CSE 417, surveyed four catalogs, revised some overgenerous scores. | Use latest ratings, distinguish catalogs from feasibility, and do not add every relevant course. |
| Overplanning recognized | User said preparation was substituting for project work and the roadmap was already sufficient. | **Controlling constraint: no roadmap expansion before Version 0.** |
| Jacob book question | Assistant judged Bill Jacob's book sufficient as a current LA resource. | No further LA book optimization is needed to start. |
| Context cleanup | User requested clean carryover, first excluding school, later explicitly restoring it. | This master file includes school and replaces the inconsistent earlier summaries. |

### Earlier statements that must not be carried forward literally

**“Read all these subjects before building.”** Not the final recommendation.

**“Version 0 requires embeddings, a graph UI, and hundreds of labels.”** Superseded by the small TF-IDF/CLI milestone.

**“The engine definitely should be multidimensional/directed/use GNNs.”** Earlier assistant enthusiasm, not a confirmed design decision.

**“The more ambitious version is novel.”** Not established by the conversation or a systematic literature review.

**“A learned output in `[0,1]` now actually has a probability interpretation.”** Requires a defined target and appropriate statistical validation; not automatically established by the numerical range or training.

**“Every advanced mathematical connection is equally relevant.”** Later ratings explicitly corrected that impression.

**“Mikulincer will immediately see a research opportunity or become a mentor.”** Availability, fit, and interest remain unknown.

**“The project will produce all listed skills in 18 months.”** A hypothetical conditional scenario, not a forecast.

---

## 18. Open questions and instructions for the next agent

### The immediate unanswered question

> **What has Yazan actually implemented, and what is the smallest current blocker between that state and the 20-document TF-IDF/top-five output?**

Do not ask him to repeat the whole project history. Ask only for the current state or missing detail needed to help.

If nothing runs, the next bounded task is likely loading the small document collection. If loading already works, move to the next unfinished transformation. Do not assume either state from this file.

### Questions intentionally left open

The corpus, user/task definition of relatedness, exact representation settings, evaluation labels, score interpretation, eventual graph display, learned models, business use case, and any formal research question are not settled.

They are not all questions to answer now. Let the smallest experiment determine which question becomes necessary next.

### Assistance priorities

1. Help Yazan attempt the next small implementation step.
2. Explain the exact mathematical or programming gap exposed by the attempt.
3. Help test and interpret the result, preserving his ownership.

Keep speculative extensions separate. Do not respond with another broad architecture, course ranking, reading list, business projection, or generated codebase unless he explicitly asks to reopen that scope.

### Keeping this context accurate

When new facts appear, record them as dated reports: what runs, what data exists, what was measured, what decision was made, and what remains unknown. Replace “unreported” only when evidence is supplied. Keep proposed work distinct from completed work, and do not erase failed experiments merely because a later method works better.

**The next useful artifact is working output from a small baseline—not a more elaborate plan for eventually producing it.**

---

## Appendix A — Complete resource inventory

**Purpose:** Preserve the bookshelf decisions so they do not need to be reconstructed. Inclusion here does not mean Yazan owns the resource, has started it, must finish it, or should buy it now.

Book descriptions below summarize the prior discussion and its cited publisher/author pages. They were not independently re-reviewed for this handoff.

### A.1 Linear algebra and probability

| Resource | Role discussed | Current disposition |
|---|---|---|
| **Bill Jacob — *Linear Functions and Matrix Theory*** | Systems, matrices, linear independence/bases/dimension, transformations, eigenvalues/eigenvectors, orthogonality, projections, least squares, and LU; geometric/numerical/symbolic viewpoints. | **Adequate current reference.** The answer to “is it good enough?” was yes for proceeding. |
| **Sheldon Axler — *Linear Algebra Done Right*** | Abstract vector spaces/maps, inner products, spectral theory and SVD; the fourth edition was discussed. | Strong theoretical alternative/reference, not another prerequisite before starting. |
| **Lloyd N. Trefethen & David Bau III — *Numerical Linear Algebra*, Twenty-Fifth Anniversary Edition** | Numerical matrix computation, factorizations, stability, eigenvalue algorithms and iterative methods. | Parked until a numerical computation question justifies it. |
| **Joseph K. Blitzstein & Jessica Hwang — *Introduction to Probability*, second edition** | Conditional probability, random variables, joint distributions, covariance/correlation, expectation, limits and stochastic examples. | Selected primary introductory probability reference in the earlier bookshelf. Not a Version 0 prerequisite. |
| **David F. Anderson, Timo Seppäläinen & Benedek Valkó — *Introduction to Probability*** | Another introductory probability treatment, including multivariate expectation/variance and conditional distributions. | Optional second perspective/problem source; substantial overlap with Blitzstein–Hwang. The full author name is Timo Seppäläinen, not “Timo O.” |

### A.2 Statistics, retrieval, information, and ML

| Resource | Role discussed | Current disposition |
|---|---|---|
| **Manning, Raghavan & Schütze — *Introduction to Information Retrieval*** | Document representations, TF-IDF, vector-space/cosine ranking, indexing, lexical retrieval and evaluation. | **Main project reference now.** A South Asian Edition appeared in the cart; edition equivalence was not separately verified. |
| **Larry Wasserman — *All of Statistics*** | Inference, estimation, testing, resampling, regression and statistical learning foundations. | Useful later bridge from probability to empirical modeling. |
| **Richard A. Johnson & Dean W. Wichern — *Applied Multivariate Statistical Analysis*** | Covariance geometry, PCA, factor/canonical-correlation methods, classification, clustering, scaling and related multivariate tools. | Strong conceptual fit; sixth edition appeared in the cart. Not needed for the initial CLI. |
| **Trevor Hastie, Robert Tibshirani & Jerome Friedman — *The Elements of Statistical Learning*, second edition** | Statistical learning, kernels, regularization, classification, clustering and dimensionality reduction. | Parked until a concrete modeling/evaluation question needs it. |
| **Thomas M. Cover & Joy A. Thomas — *Elements of Information Theory*** | Entropy, relative entropy, mutual information, conditional information and information-theoretic foundations. | Advanced reference for explicitly probabilistic questions; not a justification to call cosine dependence. |
| **Kevin P. Murphy — *Probabilistic Machine Learning: An Introduction*** | A broad probabilistic ML framework connecting representations, modeling, inference and computation. | Valuable later reference, not an initial prerequisite. |
| **Roman Vershynin — *High-Dimensional Probability*** | Concentration, random vectors/matrices, high-dimensional geometry and approximation. | Long-term theoretical resource. The cart's series information did not establish a currently preferred edition. |

### A.3 Graphs and graph ML

| Resource | Role discussed | Current disposition |
|---|---|---|
| **Mark Newman — *Networks*, second edition recommended** | Network mathematics, algorithms, statistics/measurement, models, communities and dynamics. | **Primary network-science reference.** Read selected material when it answers an implementation question. |
| **Reinhard Diestel — *Graph Theory*, sixth edition recommended** | Rigorous classical graph theory: connectivity, flows, random graphs, and broader structural topics. | “Just in case” mathematical reference; not the main book for the baseline. The cart did not identify its edition. |
| **David Easley & Jon Kleinberg — *Networks, Crowds, and Markets*** | Broad conceptual/algorithmic perspective on networks and information/social/economic applications. | Optional complement to Newman; not an extra immediate purchase requirement. |
| **William L. Hamilton — *Graph Representation Learning*** | Traditional graph methods, node embeddings, GNNs, multi-relational representations and generative graph models. | Preferred conceptual graph-ML introduction **later**. |
| **Yao Ma & Jiliang Tang — *Deep Learning on Graphs*** | Graph/deep-learning foundations, embeddings, GNN methods, robustness/scalability, complex graphs and applications. | Preferred broader follow-on to Hamilton, parked. |
| **Stanford CS224W — *Machine Learning with Graphs*** | Graph ML lectures, slides and practical material; 2023/2024 course pages were cited. | Supplementary later resource; no course enrollment or completion. |
| **Wu, Cui, Pei & Zhao, editors — *Graph Neural Networks: Foundations, Frontiers, and Applications*** | Large edited reference with specialized chapters, including link prediction and graph structure learning. | Removed from the core learning stack; optional topic-specific advanced reference. |
| **Albert-László Barabási — *Network Science*** | Weighted/network basics, models, communities, dynamics and spreading. | Initially primary; later replaced by Newman as the preferred fit. Not treated as wholly worthless or disproven. |

A dedicated spectral-graph-theory source and metric-learning literature were mentioned as possible later needs, but no additional source needs to be chosen now.

### A.4 Why two recommendations changed

**Edited GNN reference:** Yazan reported a 3.7/5 Amazon rating for the Wu/Cui/Pei/Zhao volume. The response correctly noted that an online rating alone is not a sound academic-quality assessment. The more relevant pedagogical distinction was an edited research collection versus a coherent introductory textbook. Hamilton and Ma–Tang became the preferred learning path, while the edited volume remained a possible specialized reference.

**Barabási:** Yazan supplied Lior Pachter's February 10, 2014 post, *The network nonsense of Albert-László Barabási*. Earlier responses discussed methodological criticism and switched the primary network-science recommendation to Newman. The handoff should not turn that change into a conclusion that all Barabási research or all textbook content is unreliable. The critique, claims it addresses, and any responses would require source-specific reading if reopened.

### A.5 Historical shopping cart

Yazan pasted a **12-item cart totaling $540.27 in item prices**. The table preserves the historical amounts, not live prices or confirmed purchases. Shipping/tax were separate where applicable.

| Listed item | Quoted item price |
|---|---:|
| *Introduction to Information Retrieval*, South Asian Edition | $18.60 |
| *Applied Multivariate Statistical Analysis*, sixth edition | $35.55 |
| *The Elements of Statistical Learning*, second edition | $40.61 |
| *Elements of Information Theory* | $50.07 |
| *Probabilistic Machine Learning: An Introduction* | $83.78 |
| *High-Dimensional Probability* | $59.53 |
| *Numerical Linear Algebra*, anniversary edition | $53.73 |
| *Networks, Crowds, and Markets* | $26.14 |
| Diestel, *Graph Theory* | $33.99 |
| Newman, *Networks* | $46.48 |
| *Deep Learning on Graphs* | $47.66 |
| *Graph Representation Learning* | $44.13 |
| **Item subtotal** | **$540.27** |

The earlier September advice was to prioritize Manning plus Newman: **$65.08 before shipping/tax**, or **$109.21 in item prices** with Hamilton. Later narrowing of Version 0 made even clearer that Hamilton need not be studied now and that a network textbook is not a gate to the CLI baseline. No purchases were confirmed.

---

## Appendix B — Additional undergraduate course ratings

These are the latest scores from the prior catalog review. They are **not additions to Yazan's degree plan**. Ratings assess proposed usefulness to the project, while descriptions are grounded in the source catalogs. Do not interpret a 10/10 content match as a guarantee of enrollment.

### B.1 Statistics

| Course | Rating | Content and proposed use | Source |
|---|---:|---|---|
| **STAT 391 — Quantitative Introductory Statistics for Data Science** | **9** | Statistical models, likelihood, estimation, regression/classification, clustering/PCA, validation/testing and implementation. Strong bridge from probability to evaluated models. | UW-STAT p. 4, L135–141. |
| **STAT 435 — Introduction to Statistical Machine Learning** | **9.5** | Possible topics include cross-validation, bias–variance, regularization, nonlinear methods, trees and SVMs. | UW-STAT p. 7, L237–242. |
| **STAT 441 — Multivariate Statistical Methods** | **9.5** | High-dimensional exploratory analysis, estimation/testing, classification and clustering. Close to the original multidimensional-relatedness question. | UW-STAT p. 7, L244–249. |
| **STAT 403 — Introduction to Resampling Inference** | **8.5** | Bootstrap, rerandomization and subsampling; possible tools for uncertainty in empirical comparisons. | UW-STAT p. 5, L172–177. |
| **STAT 427 — Introduction to Analysis of Categorical Data** | **8.5** | Logistic/log-linear models and ordered outcomes; useful for binary or ordinal relationship labels. | UW-STAT p. 6, L222–225. |
| **STAT 424 — Generalized Linear Models** | **8.5** | Fitting, diagnostics, inference and selection; possible interpretable relationship models. | UW-STAT p. 6, L211–214. |
| **STAT 428 — Multivariate Analysis for the Social Sciences** | **8.5** | Multivariate regression, discriminant analysis, PCA and factor analysis; relevant methods with a social-science application setting. | UW-STAT p. 7, L230–235. |
| **STAT 423 — Applied Regression and Analysis of Variance** | **8** | Regression, variable selection, diagnostics, weighting and testing; understanding contributing signals. | UW-STAT p. 6, L204–209. |
| **STAT 421 — Applied Statistics and Experimental Design** | **7.5** | Blocking, factorial designs, random/fixed effects and confounding; systematic experiments. | UW-STAT p. 6, L198–202. |
| **STAT 425 — Introduction to Nonparametric Statistics** | **7.5** | Rank tests, goodness-of-fit tests and nonparametric estimation. | UW-STAT p. 6, L216–220. |
| **STAT 341 — Probability and Mathematical Statistics II** | **About 8** | Estimation, testing, confidence intervals, likelihood and regression foundations. Its prerequisites also include STAT 311 or 390. | UW-STAT p. 4, L115–120. |
| **STAT 342 — Probability and Mathematical Statistics III** | **About 8** | Continuation requiring 341; catalog wording substantially repeats the previous course. | UW-STAT p. 4, L122–126. |
| **STAT 451 — Visualizing Data** | **8** | Data visualization using Python/R; explicit overlap with CSE 412/442 and other visualization courses. | UW-STAT p. 7, L251–255. |

CSE 416 and STAT 416 are jointly offered; its rating appears below rather than counting it twice.

### B.2 Computer science

| Course | Rating | Content and proposed use | Source |
|---|---:|---|---|
| **CSE 447 — Natural Language Processing** | **10** | Language models, text categorization, syntactic/semantic analysis and data-driven text methods. Strong content match; majors-course access must be checked. | UW-CSE p. 11, L392–397. |
| **CSE 454 — Advanced Internet and Web Services** | **10 for content** | Search engines, inverted indexes, frequency ranking, latent semantic indexing, hyperlink analysis and scalable services. Offering uncertain in the earlier schedule check. | UW-CSE p. 12, L422–425. |
| **CSE 446 — Machine Learning** | **9.5** | Supervised/unsupervised learning, regression/classification, deep learning, kernels and optimization. | UW-CSE p. 11, L386–390. |
| **CSE 416 / STAT 416 — Introduction to Machine Learning** | **9** | Practical regression, classification, clustering, retrieval, recommender systems and deep learning. Non-major option identified in earlier guidance. | UW-CSE p. 8, L289–296; UW-STAT pp. 5–6, L186–196. |
| **CSE 422 — Toolkit for Modern Algorithms** | **9** | Modern algorithm design for large/noisy data; implementation and empirical analysis of methods underlying statistics/ML. | UW-CSE p. 9, L312–316. |
| **CSE 414 — Introduction to Database Systems** | **9** | Data models, queries, transactions, tuning, warehousing and parallelism; organizing documents, relationships and results. | UW-CSE p. 8, L275–279. |
| **CSE 421 — Introduction to Algorithms** | **9** | Efficient algorithms, lower bounds, graphs and pattern matching; compare with 417 rather than automatically adding both. | UW-CSE p. 9, L307–310. |
| **CSE 442 — Data Visualization** | **8.5** | Explicit high-dimensional, network and text visualization; useful for an interpretable graph interface. | UW-CSE p. 10, L364–368. |
| **CSE 412 — Introduction to Data Visualization** | **8** | Visual encoding, exploration, uncertainty, interaction and evaluation; a non-major option to investigate. | UW-CSE p. 8, L262–268. |
| **CSE 331 — Software Design and Implementation** | **8.5** | Specifications, program structure, correctness/testing and maintainability. | UW-CSE p. 4, L137–141. |
| **CSE 403 — Software Engineering** | **8.5** | Team-based requirements, architecture, design, testing and development process. | UW-CSE p. 7, L247–251. |
| **CSE 415 — Introduction to Artificial Intelligence** | **8** | Search, MDPs, graphical models, Bayesian reasoning, reinforcement learning and neural networks; useful breadth. | UW-CSE p. 8, L281–287. |
| **CSE 452 — Introduction to Distributed Systems** | **8** | Distributed/cloud systems, storage and caches; relevant only once scale creates such a need. | UW-CSE pp. 11–12, L409–415. |
| **CSE 374 — Intermediate Programming Concepts and Tools** | **7.5** | C/C++, memory, development tools, design and testing; general engineering preparation. | UW-CSE p. 6, L207–210. |
| **CSE 440 — HCI: User Interface Design, Prototyping, and Evaluation** | **8** | Designing and evaluating usable interfaces; product-facing rather than a scoring method. | UW-CSE p. 10, L354–357. |
| **CSE 484 — Computer Security** | **8** | Security/privacy-relevant system foundations; useful for operating a product with user documents. | UW-CSE p. 15, L549–552. |

### B.3 Applied mathematics

| Course | Rating | Content and proposed use | Source |
|---|---:|---|---|
| **AMATH 482 — Computational Methods for Data Analysis** | **8.5** | Time-series/spectral analysis, filtering, PCA, mode decomposition and compression. Strong computational-data-analysis fit; not explicitly a general modern deep-learning course. | UW-AMATH p. 3, L92–97. |
| **AMATH 483 — High-Performance Scientific Computing** | **8** | Parallel computing, architectures, scientific software, validation and visualization; requires AMATH 481. | UW-AMATH p. 3, L99–104. |
| **AMATH 352 — Applied Linear Algebra and Numerical Analysis** | **7.5** | Numerical algorithms, eigenvalue problems and MATLAB/Python; compare overlap with existing preparation. | UW-AMATH pp. 1–2, L28–37. |
| **AMATH 301 — Beginning Scientific Computing** | **6.5** | Numerical programming and modeling foundations; relevant as an explicit prerequisite for 482. | UW-AMATH p. 1, L9–13. |

### B.4 Additional mathematics

| Course | Rating | Content and proposed use | Source |
|---|---:|---|---|
| **MATH 409 — Discrete Optimization** | **8.5** | Shortest paths, spanning trees, max/min-cost flows and network optimization. | UW-MATH p. 10, L342–346. |
| **MATH 340 — Abstract Linear Algebra** | **8** | Abstract spaces/maps, dual spaces, bilinear forms and inner products; theoretical depth. | UW-MATH p. 7, L233–238. |
| **MATH 381 — Discrete Mathematical Modeling** | **7.5** | Graphs, flows, combinatorics and modeling; compare additional value against 409/417. | UW-MATH p. 7, L247–253. |
| **MATH 462 — Combinatorial Theory II** | **7.5** | Structural/extremal/probabilistic combinatorics; possible graph/tree/matroid topics depend on the offering. | UW-MATH p. 12, L447–451. |
| **MATH 461 — Combinatorial Theory I** | **6.5** | Counting and combinatorial objects; possible graph topics. | UW-MATH p. 12, L441–445. |
| **MATH 465 — Numerical Analysis II** | **7.5, provisional** | Potential useful continuation, but catalog text substantially repeats 464 and does not identify the precise division. | UW-MATH pp. 12–13, L453–469. |
| **MATH 441 — Topology** | **6.5** | Metric/topological spaces, continuity, compactness and connectedness; specialized/foundational relevance. | UW-MATH p. 11, L409–412. |
| **MATH 442 — Differential Geometry** | **5.5** | Curves/surfaces in two/three dimensions, curvature and related geometry; not specifically manifold learning. | UW-MATH pp. 11–12, L414–421. |
| **MATH 443 — Differential Geometry** | **5.5** | Continuation of 442; same limitation on direct project relevance. | UW-MATH p. 12, L423–426. |

---

## Appendix C — Graduate and advanced course ratings

These were advanced content matches or possible future study targets, **not an undergraduate schedule recommendation**. Catalog level, prerequisites, instructor permission, enrollment rules and academic readiness all require separate consideration.

### C.1 Modeling, learning, inference and information

| Course | Rating | Relevant catalog content | Source |
|---|---:|---|---|
| **CSE 547 / STAT 548 — Machine Learning for Big Data** | **10** | Factorization, sparsity, clustering, latent factors, random projections, hashing, fast nearest-neighbors and parallel/online learning. | UW-CSE pp. 21–22, L793–800; UW-STAT p. 14, L502–506. |
| **CSE 517 — Natural Language Processing** | **10** | Language models, classification, tagging/parsing, semantic and discourse analysis. | UW-CSE p. 18, L663–665. |
| **STAT 535 — Statistical Learning: Modeling, Prediction, and Computing** | **9.5** | Discrete multivariate domains, graphical probability models, algorithmic/computational aspects and discrete optimization. | UW-STAT p. 13, L467–472. |
| **CSE 515 — Statistical Methods in Computer Science** | **9.5** | Graphical models, probabilistic inference, statistical learning, sequential models and decision theory. | UW-CSE p. 18, L658–661. |
| **CSE 546 — Machine Learning** | **9.5** | Predictive learning, nearest neighbors, Bayesian methods, neural models, ensembles and clustering; a prerequisite route to 547. | UW-CSE p. 21, L787–791. |
| **STAT 538 — Statistical Learning: Modeling, Prediction, and Computing** | **9** | Convex optimization, clustering/classification, entropy/KL divergence, exponential families, duality and variational approximation. | UW-STAT p. 13, L480–485. |
| **STAT 567 — Statistical Analysis of Social Networks** | **9** | Graph/matrix descriptions, network sampling and statistical analysis of network data; social-network setting. | UW-STAT p. 16, L603–607. |
| **CSE 541 — Interactive Learning** | **9** | Active learning, adaptive experimental design, bandits and adaptive collection; possible relevance to selecting pairs for human labeling. | UW-CSE p. 21, L758–761. |
| **CSE 543 — Deep Learning** | **9** | Neural architectures, attention, training and optimization with applications including NLP. | UW-CSE p. 21, L771–778. |
| **STAT 542 — Multivariate Analysis** | **8.5** | Multivariate normal, partial/multiple correlation, multivariate inference, PCA, discriminant analysis and graphical Markov models. | UW-STAT p. 13, L487–490. |
| **AMATH 563 — Inferring Structure of Complex Systems** | **8.5** | Network/graph ideas, information theory, inference and ML for reduced-order modeling of high-dimensional **dynamical systems**. | UW-AMATH p. 8, L274–279. |
| **CSE 574 — Explainable Artificial Intelligence** | **8.5** | Interpretable models, feature attributions, counterfactual, concept-based and instance-based explanations. | UW-CSE pp. 24–25, L904–912. |
| **STAT 582 — Advanced Theory of Statistical Inference II** | **8.5** | Nonparametric/semiparametric theory, kernels, concentration, ERM, complexity and empirical processes. | UW-STAT p. 18, L659–665. |

**Cautions:** A document-similarity graph is not automatically a graphical probability model. AMATH 563's combination of attractive keywords does not remove its dynamical-systems emphasis or its AMATH 561/562 prerequisites (unless instructor permission is granted). STAT 542 lists STAT 582 or permission as a prerequisite. [UW-STAT p. 13, L467–490; UW-AMATH p. 8, L274–279.]

### C.2 Numerical methods, optimization, algorithms and systems

| Course | Rating | Relevant catalog content | Source |
|---|---:|---|---|
| **MATH 584 / AMATH 584 — Numerical Linear Algebra** | **9** | SVD, QR/LU, least squares, conditioning/stability, eigenvalue problems and iterative linear solvers. | UW-MATH p. 22, L802–806; UW-AMATH p. 10, L363–367. |
| **MATH 516 / AMATH 516 — Numerical Optimization** | **9** | Steepest descent, quasi-Newton, constrained methods, penalties and nonsmooth optimization. | UW-MATH pp. 15–16, L567–574. |
| **CSE 535 — Theory of Optimization and Continuous Algorithms** | **9** | First-order methods, convergence/acceleration, gradient/subgradient/mirror/stochastic descent, sampling and linear systems. | UW-CSE p. 20, L749–753. |
| **MATH 554 — Advanced Topics in Linear Algebra I** | **8.5** | Norm geometry, maps, projections and eigenstructure; requires at least 3.5 in MATH 318 and 425. | UW-MATH p. 18, L670–674. |
| **MATH 555 — Advanced Topics in Linear Algebra II** | **9** | SVD and further instructor-selected topics. | UW-MATH p. 18, L676–679. |
| **CSE 554 — Systems for Machine Learning** | **8.5** | Training/inference systems; optimizing computation, memory and communication. | UW-CSE pp. 22–23, L831–839. |
| **CSE 525 — Randomized Algorithms and Probabilistic Analysis** | **8.5** | Sampling, Monte Carlo, randomized rounding, random graphs, chains/walks and probabilistic analysis. | UW-CSE p. 19, L689–694. |
| **MATH 514 / AMATH 514 — Networks and Combinatorial Optimization** | **8.5** | Flows, matching, cuts, integer programming connections, duality and matroids. | UW-MATH p. 15, L550–556. |
| **MATH 515 / AMATH 515 — Optimization: Fundamentals and Applications** | **8.5** | Convex/smooth/nonsmooth programming, optimality, duality, penalties and decomposition. | UW-MATH p. 15, L558–565. |
| **AMATH 582 — Computational Methods for Data Analysis** | **8.5** | Graduate-level listing with substantial descriptive overlap with AMATH 482. | UW-AMATH p. 10, L348–354. |
| **AMATH 583 — High-Performance Scientific Computing** | **8** | Graduate-level listing with substantial descriptive overlap with AMATH 483. | UW-AMATH p. 10, L356–361. |

### C.3 Unrated variable-topic and research opportunities

The earlier review intentionally did not assign fixed relevance ratings to:

- CSE 493 and CSE 599;
- MATH 480;
- AMATH 490 and AMATH 590.

Their value depends on the actual offering. The catalogs do not guarantee a particular graph-ML, information-theory, or metric-learning syllabus. [UW-CSE p. 16, L593–595; p. 27, L995–997; UW-MATH p. 13, L471–472; UW-AMATH p. 3, L106–107; p. 11, L388–389.]

Research listings discussed separately were MATH 399, STAT 499, AMATH 499 and CSE 498. Their potential value is supervised work/community, not a guaranteed package of course topics or an automatic route to project credit.

---

## Appendix D — Source register and research pointers

### D.1 Primary conversation provenance

This file is based on the supplied conversation about the Dependence Engine and relevant user background already carried into it. The controlling user statements concern the inferred weighted graph, initial text scope, schedule, courses/instructors, concern about isolation, AI ownership, and recognition of overplanning.

No implementation was inspected, no repository was fetched, and no new competitor, faculty, market, price, or enrollment investigation was performed to create this handoff. The file should not be cited as proof that such verification occurred.

### D.2 Uploaded UW catalogs

All four PDFs show September 12, 2026 capture information and a September 11, 2026 modified date. This records the **uploaded snapshot**, not a claim that every course will be offered or that a later catalog is unchanged.

| Source ID | Uploaded filename | Length | Original catalog URL |
|---|---|---:|---|
| **UW-STAT** | `STATISTICS.pdf` | 19 pages; 725 parsed lines | <https://www.washington.edu/students/crscat/stat.html> |
| **UW-CSE** | `COMPUTER SCIENCE & ENGINEERING.pdf` | 27 pages; 1,017 parsed lines | <https://www.washington.edu/students/crscat/cse.html> |
| **UW-MATH** | `MATHEMATICS.pdf` | 23 pages; 854 parsed lines | <https://www.washington.edu/students/crscat/math.html> |
| **UW-AMATH** | `APPLIED MATHEMATICS.pdf` | 11 pages; 407 parsed lines | <https://www.washington.edu/students/crscat/appmath.html> |

The course summaries and prerequisites in this document are tied to those snapshots. The original PDF files are not embedded inside this Markdown file. The catalog content essential to the project handoff is summarized here; use the original PDFs or live official catalog for a subsequent registration/degree audit.

### D.3 Official administrative and community pointers discussed earlier

These are portable pointers from the conversation, **not newly checked live information**:

| Topic | Pointer |
|---|---|
| CSE non-major options and enrollment guidance | <https://www.cs.washington.edu/academics/undergraduate/non-major-options/> |
| Preliminary CSE 2026–27 teaching schedule | <https://courses.cs.washington.edu/courses/cse000/time-sched/teaching2026-2027.html> |
| Getting started with undergraduate research | <https://www.washington.edu/undergradresearch/how-to-get-started/> |
| Undergraduate research advising | <https://www.washington.edu/undergradresearch/student-resources/advising/> |
| Research Café | <https://www.washington.edu/undergradresearch/student-resources/research-cafe/> |
| Research opportunity discovery | <https://www.washington.edu/undergradresearch/find/> |
| Mathematics undergraduate research, including reading/team opportunities | <https://math.washington.edu/undergraduate-research-opportunities> |
| eScience Data Science Office Hours | <https://escience.washington.edu/using-data-science/office-hours/> |
| MODE Lab | <https://mode.cs.washington.edu/> |

### D.4 Faculty sources supplied or discussed

Mikulincer's research profile and publication list were pasted directly by Yazan. The linked thesis and selected papers provide provenance for the subject-fit discussion:

| Source | Pointer from the supplied material |
|---|---|
| *Universality in high-dimensional systems* — thesis | <https://sites.math.washington.edu/~danmiku/slides/Thesis%20-%20Complete.pdf> |
| *Community detection and percolation of information in a geometric setting* | <https://arxiv.org/abs/2006.15574> |
| *Information and dimensionality of anisotropic random geometric graphs* | <https://arxiv.org/abs/1609.02490> |
| *Non-asymptotic approximations of neural networks by Gaussian processes* | <https://arxiv.org/abs/2102.08668> |
| *Size and depth of monotone neural networks: interpolation and approximation* | <https://arxiv.org/abs/2207.05275> |
| *How to trap a gradient flow* | <https://arxiv.org/abs/2001.02968> |
| *Time Lower Bounds for the Metropolis Process and Simulated Annealing* | <https://arxiv.org/abs/2312.13554> |
| *The Benefits of Temporal Correlations: SGD Learns k-Juntas from Random Walks Efficiently* | <https://arxiv.org/abs/2605.10237> |

These are pointers for a future specific question, not a paper-reading assignment before Version 0. No claim is made that Yazan or the assistant read and verified every linked paper.

For Bekyel, the handoff has only Yazan's statement that she is his upcoming MATH 327 instructor and that he found a number-theory connection. No fuller biography is inferred.

### D.5 Selected resource links already cited in the discussion

These links are retained for portability, not as a recommendation to reopen comparison shopping:

| Resource | Pointer |
|---|---|
| Bill Jacob, *Linear Functions and Matrix Theory* | <https://link.springer.com/book/10.1007/978-1-4612-4218-5> |
| Axler, *Linear Algebra Done Right* | <https://linear.axler.net/> |
| Anderson–Seppäläinen–Valkó, *Introduction to Probability* | <https://people.math.wisc.edu/~asv/> |
| Wasserman, *All of Statistics* | <https://link.springer.com/book/10.1007/978-0-387-21736-9> |
| Cover–Thomas, *Elements of Information Theory* | <https://onlinelibrary.wiley.com/doi/book/10.1002/047174882X> |
| Murphy, *Probabilistic Machine Learning: An Introduction* | <https://probml.github.io/book1> |
| Easley–Kleinberg, *Networks, Crowds, and Markets* | <https://www.cs.cornell.edu/home/kleinber/networks-book/> |
| Hamilton, *Graph Representation Learning* | <https://www.cs.mcgill.ca/~wlh/grl_book/> |
| Ma–Tang, *Deep Learning on Graphs* | <https://yaoma24.github.io/dlg_book/index.html> |
| Stanford CS224W, 2024 materials | <https://snap.stanford.edu/class/cs224w-2024/> |
| Diestel, *Graph Theory*, sixth edition publisher record | <https://link.springer.com/book/10.1007/978-3-662-70107-2> |
| Edited GNN reference | <https://link.springer.com/book/10.1007/978-981-16-6054-2> |
| Pachter critique supplied by Yazan | <https://liorpachter.wordpress.com/2014/02/10/the-network-nonsense-of-albert-laszlo-barabasi/> |

For resources without a link here, use the full author/title information in Appendix A if a later concrete question requires lookup. This file does not imply legal access to every book or confirm that all previously described online editions are still available.

### D.6 Prior-art pointers from the earlier discussion

| System | Pointer |
|---|---|
| Smart Connections | <https://community.obsidian.md/plugins/smart-connections> |
| Smart Related Notes | <https://community.obsidian.md/plugins/smart-related-notes> |
| Smart Graph | <https://smartconnections.app/smart-graph/> |
| Anamnesis | <https://github.com/Chepech/anamnesis> |
| Connected Papers | <https://www.connectedpapers.com/about/> |
| ResearchRabbit | <https://learn.researchrabbit.ai/en/articles/12454660-how-does-researchrabbit-work> |
| Microsoft GraphRAG | <https://www.microsoft.com/en-us/research/project/graphrag/> |
| LightRAG | <https://github.com/hkuds/lightrag> |

These pointers are not an exhaustive competitor review. A future novelty or business analysis must examine the actual relevant systems and literature rather than rely on the earlier short descriptions.

---

## Handoff summary

**Owner:** Yazan Ismail.  
**Project:** Inferred weighted relationships among text documents, with broader knowledge-object ambitions parked.  
**Immediate output:** About 20 documents, TF-IDF/cosine, five highest-scoring other documents each, CLI sufficient.  
**Actual implementation/evaluation state:** Not reported; check before assuming.  
**Learning preference:** Attempt, identify a specific gap, study, apply, test; preserve technical ownership.  
**School context:** UW mathematics; September 30 start; MATH 327/Bekyel and MATH 407/Mikulincer; broader planned coursework recorded above.  
**Work constraint:** Monday–Friday, 2:30–11 p.m.; project workload must be flexible.  
**Social need:** Peers and occasional mentorship, not solitary work sustained only by a growing roadmap.  
**Biggest current process risk:** Overplanning replacing implementation.  
**Controlling rule:** **No more roadmap expansion until Version 0 exists.**
