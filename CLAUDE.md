# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python package that implements document-related tools exposed through an MCP (Model Context Protocol) server interface for seamless integration with AI assistants. The package converts and processes various document formats (DOCX, PDF, etc.) into markdown text.

## Environment Setup

**Python Version**: Requires Python 3.10 or higher (specified in pyproject.toml)

### Initial Setup

```bash
# Create virtual environment (use python3 on Windows if multiple versions installed)
python3 -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On Unix/macOS:
source .venv/bin/activate

# Install in development mode
pip install -e .
```

Note: The README mentions `uv` commands, but standard Python tooling works if `uv` is not available.

## Running and Testing

```bash
# Run the MCP server
python main.py
# Or with activated venv:
.venv/Scripts/python main.py

# Run all tests
pytest
# Or with activated venv:
.venv/Scripts/pytest

# Run a specific test file
pytest tests/test_document.py

# Run a specific test class or method
pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx
```

## Architecture

### MCP Server Pattern

The codebase uses FastMCP from the `mcp.server.fastmcp` module to create an MCP server that exposes tools to AI assistants.

**Key Pattern**: Tools are defined as regular Python functions in the `tools/` directory and registered with the MCP server in `main.py`:

```python
from mcp.server.fastmcp import FastMCP
from tools.math import add

mcp = FastMCP("docs")
mcp.tool()(add)  # Register tool as MCP tool

if __name__ == "__main__":
    mcp.run()
```

### Tool Definition Standards

All tools follow a specific pattern for MCP compatibility:

1. **Function Parameters and Types**: Always apply appropriate type annotations to all function arguments and return types. Use `pydantic.Field` for parameter descriptions.
   ```python
   from pydantic import Field

   def my_tool(
       param1: str = Field(description="Detailed description of this parameter"),
       param2: int = Field(description="Explain what this parameter does")
   ) -> ReturnType:
   ```

   Type annotations are required for MCP tools to properly validate inputs and generate correct schemas.

2. **Docstring Structure**: Tool docstrings must include:
   - One-line summary at the top
   - Detailed explanation of functionality
   - "When to use:" section explaining appropriate use cases
   - "Examples:" section with expected input/output (using doctest format)

   Example from `tools/math.py`:
   ```python
   """Add two numbers together.

   Takes two numerical inputs and returns their sum. This tool handles
   integers and floating point numbers.

   When to use:
   - When you need to perform simple addition
   - When you need precise numerical calculation

   Examples:
   >>> add(2, 3)
   5.0
   """
   ```

3. **Registration**: Tools must be imported and registered in `main.py` using `mcp.tool()(function_name)`

### Directory Structure

```
tools/          # Tool implementations - one file per tool domain
  __init__.py
  document.py   # Document conversion utilities
  math.py       # Mathematical operation tools
tests/          # pytest test suite
  fixtures/     # Test data files (DOCX, PDF samples)
  test_document.py
main.py         # MCP server entry point and tool registration
```

### Current Tools

- **math.py**: `add()` - Simple numerical addition with Field-annotated parameters
- **document.py**: `binary_document_to_markdown()` - Converts binary document data (DOCX, PDF) to markdown using the markitdown library

### Testing Pattern

Tests use pytest with class-based organization. Test fixtures (sample files) are stored in `tests/fixtures/` and referenced using relative paths:

```python
class TestBinaryDocumentToMarkdown:
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
```

## Dependencies

Core dependencies (from pyproject.toml):
- **mcp[cli]==1.8.0**: MCP server framework (pinned version)
- **markitdown[docx,pdf]>=0.1.1**: Document conversion library with DOCX and PDF support
- **pydantic>=2.11.3**: Data validation and Field annotations for tool parameters
- **pytest>=8.3.5**: Testing framework

## Adding New Tools

To add a new tool:

1. Create a function in an appropriate file under `tools/` (create new file if needed for different domain)
2. Use `Field` from pydantic for all parameters with detailed descriptions
3. Write comprehensive docstring following the standard format (summary, explanation, "When to use", "Examples")
4. Import and register the tool in `main.py` using `mcp.tool()(your_function)`
5. Add tests in `tests/` following the existing pattern
