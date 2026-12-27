"""Regression tests for Markdown that used to fail or render wrong."""

import unittest
from md_to_html import markdown_to_html_node


class TestMarkdownEdgeCases(unittest.TestCase):
    """Check the final HTML of each case."""

    def assert_html(self, markdown, expected):
        """Compare the HTML inside the root div."""
        html = markdown_to_html_node(markdown).to_html()
        self.assertEqual(html, f"<div>{expected}</div>")

    def test_list_with_asterisks(self):
        """Asterisks are list markers, also next to bold text."""
        self.assert_html("* **one** x\n* two", "<ul><li><b>one</b> x</li><li>two</li></ul>")

    def test_bold_paragraph_is_not_a_list(self):
        """Two asterisks at the start are bold, not a list."""
        self.assert_html("**bold** text", "<p><b>bold</b> text</p>")

    def test_code_language_is_not_content(self):
        """The language after the fence is not printed."""
        self.assert_html("```python\nx = 1\n```", "<pre><code>x = 1\n</code></pre>")

    def test_code_without_language(self):
        """A fence without language keeps working."""
        self.assert_html("```\nx = 1\n```", "<pre><code>x = 1\n</code></pre>")

    def test_blank_line_inside_code(self):
        """A blank line does not end a code block."""
        self.assert_html("```\na\n\nb\n```\n\nend", "<pre><code>a\n\nb\n</code></pre><p>end</p>")

    def test_underscores_inside_words(self):
        """snake_case is plain text, and italics still work next to it."""
        self.assert_html("a snake_case_name and _italic_", "<p>a snake_case_name and <i>italic</i></p>")

    def test_inline_code_is_literal(self):
        """Delimiters inside inline code are not converted."""
        self.assert_html("use `_a_ **b**`", "<p>use <code>_a_ **b**</code></p>")


if __name__ == "__main__":
    unittest.main()
