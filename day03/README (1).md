# Topic 3 — Retrieval-Augmented Generation (RAG)

## Project Overview

This notebook demonstrates a basic Retrieval-Augmented Generation (RAG) workflow using a customer-support scenario for a fictional company called **AcmeCloud**.

The project explores how an AI assistant can retrieve relevant information from policy documents and use that information to generate answers grounded in the supplied policies. It also demonstrates why retrieval quality, document chunking, and the amount of retrieved context matter.

## Objectives

- Understand the difference between answering with an LLM alone and answering with RAG.
- Split a policy document into meaningful, section-based chunks.
- Compare simple keyword-overlap retrieval with semantic vector retrieval.
- Use retrieved policy passages as context for an LLM.
- Compare retrieval results and generated answers using different `TOP_K` settings.
- Identify unsupported claims and check whether generated answers are grounded in the policy evidence.

## Technologies Used

- **Python 3**
- **PyTorch** — model loading and inference
- **Hugging Face Transformers** — tokenizer and Qwen language model
- **Qwen 2.5 Instruct** — answer generation
- **Sentence Transformers** — text embeddings
- **all-MiniLM-L6-v2** — embedding model for semantic retrieval
- **NumPy-style vector operations** — cosine-similarity ranking through normalized embedding dot products
- **Jupyter Notebook / Kaggle Notebook** — development and execution environment

## Project Workflow

### 1. Load the language model

The notebook loads a Qwen 2.5 Instruct model for generating responses.

- GPU available: selects `Qwen/Qwen2.5-3B-Instruct`.
- CPU: selects `Qwen/Qwen2.5-1.5B-Instruct`.

The model uses greedy decoding so that generation is deterministic for the same inputs and settings.

### 2. Generate a baseline answer without RAG

A customer-support ticket is sent directly to the LLM without supplying policy excerpts.

This baseline helps demonstrate that an LLM may produce an answer without having access to the company's actual policy evidence.

### 3. Prepare and chunk the policy document

The notebook contains five sample AcmeCloud policies:

| Policy ID | Topic |
|---|---|
| POL-01 | Duplicate Charges |
| POL-02 | Standard Subscription Refunds |
| POL-03 | Account Lockouts & Login Codes |
| POL-04 | Downgrades & Plan Changes |
| POL-05 | Tax & VAT Adjustments |

It first demonstrates naive fixed-character chunking with a chunk size of 180 characters. It then creates section-aware chunks using the policy sections and their IDs.

Section-aware chunking keeps related rules, conditions, deadlines, and exceptions together.

### 4. Compare retrieval methods

Two retrieval approaches are implemented:

**Keyword Overlap Retrieval**
- Converts text into lowercase keywords.
- Removes common stop words.
- Counts the unique words shared by the customer question and each policy chunk.
- Ranks chunks by the number of matching words.

**Vector Retrieval**
- Uses the `all-MiniLM-L6-v2` Sentence Transformer model.
- Converts policy chunks and customer questions into normalized embeddings.
- Calculates similarity using the dot product of normalized embeddings.
- Returns the highest-ranked policy chunks.

The notebook highlights that exact keyword matching can miss paraphrases, while vector similarity does not automatically guarantee that a passage is relevant.

### 5. Generate grounded answers

The retrieved policy passages are added to the customer's question and supplied to the Qwen model.

The grounded system prompt instructs the assistant to:
- Answer using only the supplied policy excerpts.
- Include relevant conditions.
- Cite policy IDs in square brackets.
- Say when the supplied policy does not specify an answer.
- Avoid inventing procedures, timelines, or exceptions.

### 6. Experiment with TOP_K

The student exercise compares retrieval with different values of `TOP_K`:

- `TOP_K = 1`
- `TOP_K = 2`
- `TOP_K = 3` (optional)

The notebook compares keyword and vector retrieval for three customer tickets. It also provides an option to display the full retrieved passages using `SHOW_EVIDENCE = True`.

### 7. Explore the effect of additional context

The final demonstration compares answers generated with all five policy sections against answers generated with selected policy evidence.

This illustrates that adding more context does not necessarily improve an answer.

## How to Run

### Option 1: Google Colab

1. Open [Google Colab](https://colab.research.google.com/).
2. Upload `sessions-3-rag.ipynb`.
3. Select a runtime. A GPU is recommended for the lab.
4. Enable internet access if the required model weights are not already available.
5. Install the required Python packages if they are not already installed:

   ```bash
   pip install torch transformers sentence-transformers accelerate
   ```

6. Run the notebook cells in order, from top to bottom.
7. Follow the student exercise and change `TOP_K` to compare the retrieval results.

### Option 2: Kaggle Notebook

1. Upload or import `sessions-3-rag.ipynb` into Kaggle Notebooks.
2. Enable Internet in the notebook settings if model weights need to be downloaded.
3. Select GPU if available and recommended for your session.
4. Run all cells in order.

**Note:** The notebook's model selection is based on GPU availability. It is not an automatic retry mechanism if a model fails to load.

## Student Experiment

The main exercise is to compare retrieval and generated answers for three customer-support tickets.

Change the following setting in the notebook:

```python
TOP_K = 1
```

Run the experiment again with:

```python
TOP_K = 2
```

Optionally, try:

```python
TOP_K = 3
```

To display complete retrieved policy passages, change:

```python
SHOW_EVIDENCE = True
```

Compare:
- Which policy sections were retrieved?
- Did retrieval include the expected policy?
- Did increasing `TOP_K` improve the evidence?
- Were the generated answers supported by the retrieved policy?
- Did additional context introduce irrelevant information?

## Key Learning Outcomes

After completing this notebook, you should understand:

- The basic workflow of Retrieval-Augmented Generation.
- Why an LLM-only response may lack policy evidence.
- Why meaningful document chunking is important.
- The difference between keyword matching and semantic vector retrieval.
- How retrieved context is included in an LLM prompt.
- Why generated answers and citations must be checked against the original evidence.
- Why retrieving more passages does not always produce better answers.

## Files

```text
.
└── sessions-3-rag.ipynb
```

## Conclusion

This project demonstrates a basic RAG-based customer-support assistant and compares two retrieval methods: keyword overlap and semantic vector retrieval.

It shows how relevant policy evidence can help an LLM produce more grounded answers, while highlighting the importance of good chunking, retrieval quality, and careful verification of generated responses.
