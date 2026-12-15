
import json
from pathlib import Path
import pymupdf
from collections import Counter


# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Locate the metadata and textbook dataset
MANIFEST_PATH = PROJECT_ROOT / "data" / "manifest.json"
DATASET_ROOT = PROJECT_ROOT / "NCERT_RAG_DATA"
PAGES_PATH = PROJECT_ROOT / "data" / "pages.jsonl"
def load_manifest():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as file:
        manifest = json.load(file)

    return manifest["documents"]
def load_pages():
    pages = []

    with open(PAGES_PATH, "r", encoding="utf-8") as file:
        for line in file:
            pages.append(json.loads(line))

    return pages
def inspect_pdfs(documents, dataset_root=DATASET_ROOT):
    total_pages = 0
    missing_files = []
    incorrect_page_counts = []
    unreadable_files = []

    for document in documents:
        relative_path = Path(document["relative_path"]).relative_to(
            "NCERT_RAG_DATA"
        )
        pdf_path = dataset_root / relative_path

        if not pdf_path.exists():
            missing_files.append(document["pdf_filename"])
            continue

        try:
            with pymupdf.open(pdf_path) as pdf:
                actual_pages = pdf.page_count

            total_pages += actual_pages

            expected_pages = document["physical_page_count"]

            if actual_pages != expected_pages:
                incorrect_page_counts.append(document["pdf_filename"])

        except Exception:
            unreadable_files.append(document["pdf_filename"])

    return (
        total_pages,
        missing_files,
        incorrect_page_counts,
        unreadable_files
    )

def validate_page_ids(pages, documents):
    expected_pages = {
        (document["document_id"], page_number)
        for document in documents
        for page_number in range(
            1, document["physical_page_count"] + 1
        )
    }

    actual_pages = {
        (page["document_id"], page["physical_page_number"])
        for page in pages
    }
    actual_page_counts = Counter(
        (page["document_id"], page["physical_page_number"])
        for page in pages
    )

    duplicate_pages = [
        page for page, count in actual_page_counts.items()
        if count > 1
    ]

    duplicate_ids = [
        page_id
        for page_id, count in Counter(
            page["page_id"] for page in pages
        ).items()
        if count > 1
    ]

    missing_pages = expected_pages - actual_pages
    unexpected_pages = actual_pages - expected_pages

    return (
        len(set(page["page_id"] for page in pages)),
        duplicate_ids,
        missing_pages,
        unexpected_pages,
        duplicate_pages
    )
def main():
    documents = load_manifest()
    pages = load_pages()

    total_pages = 0
    all_missing = []
    all_incorrect = []
    all_unreadable = []

    print("\n===== NCERT BIOLOGY DATASET REPORT =====")

    for class_number in sorted({doc["class"] for doc in documents}):
        class_documents = [
            doc for doc in documents
            if doc["class"] == class_number
        ]

        actual_pages, missing, incorrect, unreadable = inspect_pdfs(
            class_documents
        )

        total_pages += actual_pages
        all_missing.extend(missing)
        all_incorrect.extend(incorrect)
        all_unreadable.extend(unreadable)

        print(f"\nClass {class_number}:")
        print(f"PDFs: {len(class_documents) - len(missing) - len(unreadable)}")
        print(f"Pages counted: {actual_pages}")

    expected_pages = sum(
        doc["physical_page_count"] for doc in documents
    )

    (
        unique_count,
        duplicate_ids,
        missing_pages,
        unexpected_pages,
        duplicate_pages,
    ) = validate_page_ids(pages, documents)

    print("\nOverall:")
    print(f"Documents: {len(documents)}")
    print(f"PDF pages: {total_pages}/{expected_pages}")
    print(f"Unique Page IDs: {unique_count}")
    print(f"Missing Pages: {len(missing_pages)}")
    print(f"Unexpected Pages: {len(unexpected_pages)}")
    print(f"Duplicate Page IDs: {len(duplicate_ids)}")
    print(f"Duplicate Page Positions: {len(duplicate_pages)}")
    print(f"Missing PDFs: {all_missing}")
    print(f"Incorrect page counts: {all_incorrect}")
    print(f"Unreadable PDFs: {all_unreadable}")


if __name__ == "__main__":
    main()