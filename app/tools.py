from pathlib import Path
from typing import Annotated

import wikipedia
from langchain_core.tools import tool
from tavily import TavilyClient

from .config import settings

# -----------------------------
# Tavily Client
# -----------------------------
tavily_client = (
    TavilyClient(api_key=settings.TAVILY_API_KEY)
    if settings.TAVILY_API_KEY
    else None
)

FILES_DIR = Path("data/files")
FILES_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================================
# WEB SEARCH
# ==========================================================
@tool
def web_search(query: Annotated[str, "Search the web for recent information"]) -> str:
    """
    Search the web using Tavily.
    """

    if tavily_client is None:
        return "Tavily API key is missing."

    try:
        result = tavily_client.search(
            query=query,
            search_depth="advanced",
            max_results=5,
        )

        output = []

        for item in result.get("results", []):
            output.append(
                f"""
Title: {item.get("title")}

URL: {item.get("url")}

Content:
{item.get("content")}
"""
            )

        return "\n\n".join(output)

    except Exception as e:
        return str(e)


# ==========================================================
# WIKIPEDIA
# ==========================================================
@tool
def wikipedia_search(
    query: Annotated[str, "Search Wikipedia"]
) -> str:
    """
    Search Wikipedia.
    """

    try:
        return wikipedia.summary(query, sentences=5)

    except wikipedia.DisambiguationError as e:
        return (
            "Multiple results found:\n"
            + "\n".join(e.options[:10])
        )

    except Exception as e:
        return str(e)


# ==========================================================
# SAVE FILE
# ==========================================================
@tool
def save_file(
    filename: Annotated[str, "Filename"],
    content: Annotated[str, "Content to save"],
) -> str:
    """
    Save text into a file.
    """

    try:
        path = FILES_DIR / filename

        path.write_text(
            content,
            encoding="utf-8",
        )

        return f"Saved to {path}"

    except Exception as e:
        return str(e)


# ==========================================================
# READ FILE
# ==========================================================
@tool
def read_file(
    filename: Annotated[str, "Filename"],
) -> str:
    """
    Read a saved file.
    """

    try:

        path = FILES_DIR / filename

        if not path.exists():
            return "File not found."

        return path.read_text(
            encoding="utf-8"
        )

    except Exception as e:
        return str(e)


# ==========================================================
# LIST FILES
# ==========================================================
@tool
def list_files() -> str:
    """
    List all saved files.
    """

    files = sorted(FILES_DIR.glob("*"))

    if not files:
        return "No files available."

    return "\n".join(file.name for file in files)


# ==========================================================
# DELETE FILE
# ==========================================================
@tool
def delete_file(
    filename: Annotated[str, "Filename"],
) -> str:
    """
    Delete a file.
    """

    try:

        path = FILES_DIR / filename

        if not path.exists():
            return "File not found."

        path.unlink()

        return f"{filename} deleted."

    except Exception as e:
        return str(e)


# ==========================================================
# ALL TOOLS
# ==========================================================
TOOLS = [
    web_search,
    wikipedia_search,
    save_file,
    read_file,
    list_files,
    delete_file,
]