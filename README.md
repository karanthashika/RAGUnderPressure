# RAG Under Pressure

*From Basic Retrieval to a Grounded NCERT Biology RAG System*

**GeekHaven OpenCode · IIIT Allahabad**

When a student asks a Biology question, which textbook passages should an assistant read before answering? Retrieval-Augmented Generation (RAG) first searches a collection for useful evidence, then gives that evidence to a model to help it answer. If retrieval misses the relevant page, the model may never see the information it needs.

In this beginner-friendly project, you build the search step. Try different ways to split chapters, rank passages and inspect which pages your search finds or misses. The goal is to understand how retrieval choices affect the evidence available for an answer.

## Dataset

[Download the NCERT Biology dataset](https://drive.google.com/drive/folders/1sBtIGsp5S-QEmpFrGldIeYEYgLQHDP06?usp=sharing) · [Folder layout and metadata](data/README.md)

The collection contains **32 chapter PDFs** from Classes 11 and 12, covering **480 physical pages**. Each page has an official Page ID so you can trace passages back to their sources. Download the PDFs separately. They are excluded from the GitHub repository and Starter Pack.

## Starter Pack

The Python 3.12.10 utilities extract page text, validate passages and ranked results, and measure **Page Recall@K**. You supply the retrieval algorithm. You can try the synthetic examples before downloading the textbooks.

**[Get Started with the Starter Pack](starter/README.md)**

Once your retriever works, try the [60-question NCERT Biology benchmark](benchmarks/README.md). Use the question text for ranking and save the gold labels for evaluation.

## Dataset Exploration Utility

The repository also includes a dataset exploration script at `scripts/explore_dataset.py`. It helps inspect and validate the NCERT Biology dataset.

### Requirements

- Python 3.12
- PyMuPDF

Install the project dependencies:

```powershell
pip install -r starter/requirements.txt
```

### Run

After downloading and placing the NCERT Biology PDFs in the expected `NCERT_RAG_DATA` folder, run:

```powershell
python scripts/explore_dataset.py
```

The utility checks PDF availability, physical page counts, Page ID coverage, duplicate identifiers, and page-position discrepancies. It also displays page totals separately for Classes 11 and 12.

## Learning resources

| Resource | What you'll learn |
| --- | --- |
| [CampusX — Generative AI using LangChain](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0) | A beginner's introduction to generative AI, document processing, embeddings and RAG. |
| [DeepLearning.AI — Retrieval Augmented Generation](https://www.deeplearning.ai/courses/retrieval-augmented-generation/) | The official video course covers retrieval, search techniques, RAG system design and evaluation. |
| [Original RAG Research Paper — Lewis et al. (2020)](https://arxiv.org/abs/2005.11401) | Optional advanced reading on the research behind RAG. |

## Contributing

Build your implementation in your own repository and share what you learned. See [how to contribute](CONTRIBUTING.md) for the report format and pull request checklist.
