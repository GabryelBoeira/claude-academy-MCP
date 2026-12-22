# Pacote do MCP-SDK para python
from pydantic import Field
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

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
def read_doc_contents(doc_id: str = Field(description="The ID of the document to read")):
    if doc_id not in docs:
        raise ValueError(f"Document: {doc_id} not found.")

    return docs[doc_id]


# Write a tool to edit a doc
@mcp.tool(
    name="edit_doc_contents",
    description="Edits the contents of a document given its ID and new content.",
)
def edit_doc_contents(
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
        raise ValueError(f"Content not found in document: {doc_id}.")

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


# Write a prompt to rewrite a doc in markdown format
@mcp.prompt(
    name="format",
    description="Rewrites the content of a document in a markdown format.",
)
def format_document(doc_id: str = Field(description="Id of the document to format"),) -> list[base.Message]:

    prompt = f"""
                Your goal is to reformat a document to be written with markdown syntax.
                
                The id of the document you need to reformat is:
                    <document_id>
                    {doc_id}
                    </document_id>
                
                Add in headers, bullet points, tables, etc as necessary. Feel free to add in structure.
                Use the 'edit_doc_contents' tool to edit the document. After the document has been edited, respond with the final version of the doc. Don't explain your changes.
            """

    return [base.UserMessage(prompt)]


# Write a prompt to summarize a doc
@mcp.prompt(
    name="summarize",
    description="Summarizes the content of a document.",
)
def summarize_document(
    doc_id: str = Field(description="Id of the document to summarize"),
) -> list[base.Message]:

    prompt = f"""
                Your goal is to summarize the contents of a document.

                The id of the document you need to summarize is:
                    <document_id>
                    {doc_id}
                    </document_id>

                Use the 'read_doc_contents' tool to read the document.
                Then write a concise summary with the key points as bullet points.
                Don't edit the document.
            """

    return [base.UserMessage(prompt)]


if __name__ == "__main__":
    mcp.run(transport="stdio")
