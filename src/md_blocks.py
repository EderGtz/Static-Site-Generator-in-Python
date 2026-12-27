"""Module for parsing and classifying Markdown blocks, returning lists of block str."""

from enum import Enum

class BlockType(Enum):
    """Enum representing supported Markdown block categories."""
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered list"
    RAW_HTML = "raw_html"
    HR = "hr"

def markdown_to_blocks(text):
    """Split raw Markdown text into a list of cleaned block strings.

    A blank line ends a block, except inside a fenced code block."""
    blocks = []
    current_block = []
    inside_code = False
    for line in text.split("\n"):
        #A line like ```code``` opens and closes the fence by itself
        if line.strip().startswith("```") and line.count("```") == 1:
            inside_code = not inside_code
        if line == "" and not inside_code:
            blocks.append("\n".join(current_block).strip())
            current_block = []
            continue
        current_block.append(line)
    blocks.append("\n".join(current_block).strip())
    return [block for block in blocks if block != ""]

def block_to_block_type(md_block):
    """Determine the BlockType of a specific Markdown block string."""
    #heading
    if md_block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    #code. Does not consider a \n after the first ```, because you can specify the lenguage there
    if md_block.startswith("```") and md_block.endswith("```"):
        return BlockType.CODE
    #quote
    block_splitted = md_block.split("\n")
    if md_block.startswith(">"):
        for line in block_splitted:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    #unordered list
    if md_block.startswith(("- ", "* ")):
        for line in block_splitted:
            if line == "":
                continue
            if not line.startswith(("- ", "* ")):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    #ordered list
    if md_block.startswith("1. "):
        counter = 1
        for line in block_splitted:
            if line == "":
                continue
            if not line.startswith(f"{counter}. "):
                return BlockType.PARAGRAPH
            counter += 1
        return BlockType.ORDERED_LIST
    # raw HTML block — pass through unchanged
    import re as _re
    if _re.match(r'^\s*<[a-zA-Z][^>]*>', md_block):
        return BlockType.RAW_HTML
    #If none of above are met, is a normal paragraph
    # horizontal rule — --- or *** or ___ on its own line
    stripped = md_block.strip()
    if stripped in ("---", "***", "___"):
        return BlockType.HR
    return BlockType.PARAGRAPH
