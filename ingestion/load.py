from llama_cloud import LlamaCloud
from langchain_core.documents import Document

def load_pdfs_as_markdown(file_path: str)-> list[Document]:    
    client = LlamaCloud()

    # upload the pdf
    file = client.files.create(
        file=file_path,
        purpose="parse"
    )

    # parse it to mardown
    result = client.parsing.parse(
        file=file.id,
        tier="agentic",
        version="latest",
        expand=["markdown"]
    )

    # wrapping up into the langchain document.
    documents = []
    for page in result.markdown.pages:
        if page.success and page.markdown:
            documents.append(
                Document(
                    page_content=page.markdown,
                    metadata={
                        "source": file_path,
                        "page": page.page_number
                    }
                )
            )

    print(f"Loaded Documents: {len(documents)}")
    return documents

