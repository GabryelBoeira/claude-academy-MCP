# Pacote do MCP-SDK para python
from pydantic import Field
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


# Write a tool to read a doc
@mcp.tool(
    name="read_doc_contents",
    description="Reads the contents of a document given its ID.",
)
def read_document(doc_id: str = Field(description="The ID of the document to read")):
    if doc_id not in docs:
        raise ValueError(f"Document: {doc_id} not found.")

    return docs[doc_id]


# Write a tool to edit a doc
@mcp.tool(
    name="edit_doc_contents",
    description="Edits the contents of a document given its ID and new content.",
)
def edit_document(
    doc_id: str = Field(description="The ID of the document to edit"),
    old_content: str = Field(
        description="The old content of the document replaced, equals the current content of the document"
    ),
    new_str: str = Field(description="The new content for the document"),
):

    if doc_id not in docs:
        raise ValueError(f"Document: {doc_id} not found.")

    current = docs[doc_id]
    if old_content not in current:
        return f"Content not found in document: {doc_id}."

    docs[doc_id] = current.replace(old_content, new_str)
    return f"Document: {doc_id} has been updated."


# Write a direct resource to return all doc id's
@mcp.resource(
    "docs://documents",
    name="list_documents",
    mime_type="application/json",
    description="Returns a list of all document IDs available in the system.",
)
def list_documents():
    return list(docs.keys())


# Write a Templated resource to return the contents of a particular doc
@mcp.resource(
    "docs://documents/{doc_id}",
    name="get_document_contents",
    mime_type="text/plain",
    description="Returns the contents of a specific document.",
)
def get_document_contents(doc_id: str):
    if doc_id not in docs:
        raise ValueError(f"Document with ID {doc_id} not found.")
    return docs[doc_id]



# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
