from markitdown import MarkItDown, StreamInfo
from io import BytesIO
import os
from pathlib import Path
from pydantic import Field


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    file_path: str = Field(description="Path to the PDF or DOCX file to convert (absolute or relative path)")
) -> str:
    """Converts a PDF or DOCX file to markdown-formatted text.

    Takes a file path to a PDF or DOCX document, reads the file from disk,
    and converts its contents to markdown format. Supports both absolute and
    relative paths.

    When to use:
    - When you have a PDF or DOCX file on disk that needs to be converted to markdown
    - When you need to extract and format text content from document files
    - When you want to process document contents for further analysis or display

    Examples:
    >>> document_path_to_markdown("documents/report.pdf")
    '# Report Title\\n\\nContent here...'
    >>> document_path_to_markdown("C:/Users/Documents/presentation.docx")
    '# Presentation\\n\\n## Slide 1\\n...'
    """
    # Validate file exists
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    # Extract and validate file extension
    extension = path.suffix.lower()
    if extension not in ['.pdf', '.docx']:
        raise ValueError(f"Unsupported file type: {extension}. Only .pdf and .docx files are supported.")

    # Read file as binary data
    try:
        with open(path, 'rb') as f:
            binary_data = f.read()
    except PermissionError:
        raise PermissionError(f"Permission denied reading file: {file_path}")
    except Exception as e:
        raise IOError(f"Error reading file {file_path}: {str(e)}")

    # Convert to markdown using existing function
    # Remove the leading dot from extension for the converter
    file_type = extension[1:]
    return binary_document_to_markdown(binary_data, file_type)
