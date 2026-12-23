from langchain_text_splitters import MarkdownHeaderTextSplitter
from langchain_core.documents import Document

def chunk_documents(documents: list[Document])-> list[Document]:
    splitter =  MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "h1"),
            ("##", "h2"),
            ("###", "h3"),
            ("####", "h4")
        ]
    )

    chunks = []
    for doc in documents:
        splits = splitter.split_text(doc.page_content)

        for split in splits:
            split.metadata.update(doc.metadata)
            chunks.append(split)

    print(f"Created {len(chunks)} chunks.")

    return chunks
