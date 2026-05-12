from pathlib import Path
from unittest.mock import MagicMock, patch

from src.renderer import markdown_to_pdf, open_file, prettier_lists


class TestPrettierLists:
    def test_empty_list_returns_empty_string(self):
        assert prettier_lists([]) == ""

    def test_none_returns_empty_string(self):
        assert prettier_lists(None) == ""

    def test_single_item(self):
        assert prettier_lists(["Python"]) == "  * Python"

    def test_multiple_items_joined_with_bullet(self):
        result = prettier_lists(["Python", "Go", "Rust"])
        assert result == "  * Python\n  * Go\n  * Rust"

    def test_items_with_spaces_preserved(self):
        result = prettier_lists(["item with spaces", "another item"])
        assert "item with spaces" in result
        assert "another item" in result

    def test_starts_with_bullet_prefix(self):
        result = prettier_lists(["first"])
        assert result.startswith("  * ")

    def test_two_items(self):
        result = prettier_lists(["a", "b"])
        lines = result.split("\n")
        assert len(lines) == 2
        assert all(line.startswith("  * ") for line in lines)


class TestMarkdownToPdf:
    @patch("src.renderer.atexit")
    @patch("src.renderer.HTML")
    def test_returns_path(self, mock_html, mock_atexit):
        mock_html.return_value = MagicMock()
        result = markdown_to_pdf("# Hello")
        assert isinstance(result, Path)

    @patch("src.renderer.atexit")
    @patch("src.renderer.HTML")
    def test_temp_file_has_pdf_suffix(self, mock_html, mock_atexit):
        mock_html.return_value = MagicMock()
        result = markdown_to_pdf("# Hello")
        assert result.suffix == ".pdf"

    @patch("src.renderer.atexit")
    @patch("src.renderer.HTML")
    def test_calls_write_pdf_on_temp_path(self, mock_html, mock_atexit):
        mock_instance = MagicMock()
        mock_html.return_value = mock_instance
        result = markdown_to_pdf("# Hello")
        mock_instance.write_pdf.assert_called_once_with(result)

    @patch("src.renderer.HTML")
    def test_uses_provided_path(self, mock_html, tmp_path):
        mock_instance = MagicMock()
        mock_html.return_value = mock_instance
        output_path = tmp_path / "output.pdf"

        result = markdown_to_pdf("# Hello", output_path)

        assert result == output_path
        mock_instance.write_pdf.assert_called_once_with(output_path)

    @patch("src.renderer.HTML")
    def test_no_atexit_registered_for_provided_path(self, mock_html, tmp_path):
        mock_html.return_value = MagicMock()
        with patch("src.renderer.atexit") as mock_atexit:
            markdown_to_pdf("# Hello", tmp_path / "out.pdf")
        mock_atexit.register.assert_not_called()

    @patch("src.renderer.atexit")
    @patch("src.renderer.HTML")
    def test_registers_atexit_cleanup_for_temp_file(self, mock_html, mock_atexit):
        mock_html.return_value = MagicMock()
        markdown_to_pdf("# Hello")
        mock_atexit.register.assert_called_once()

    @patch("src.renderer.atexit")
    @patch("src.renderer.HTML")
    def test_converts_markdown_bold_to_html(self, mock_html, mock_atexit):
        mock_html.return_value = MagicMock()
        markdown_to_pdf("**bold text**")
        html_string = mock_html.call_args.kwargs["string"]
        assert "<strong>bold text</strong>" in html_string

    @patch("src.renderer.atexit")
    @patch("src.renderer.HTML")
    def test_wraps_content_in_pdf_html_template(self, mock_html, mock_atexit):
        mock_html.return_value = MagicMock()
        markdown_to_pdf("content")
        html_string = mock_html.call_args.kwargs["string"]
        assert "<!doctype html>" in html_string

    @patch("src.renderer.atexit")
    @patch("src.renderer.HTML")
    def test_heading_converted_to_h1(self, mock_html, mock_atexit):
        mock_html.return_value = MagicMock()
        markdown_to_pdf("# My Title")
        html_string = mock_html.call_args.kwargs["string"]
        assert "<h1>" in html_string or "<h1 " in html_string


class TestOpenFile:
    @patch("subprocess.run")
    def test_macos_uses_open_command(self, mock_run):
        with patch("sys.platform", "darwin"):
            open_file(Path("/tmp/test.pdf"))
        cmd = mock_run.call_args[0][0]
        assert cmd[0] == "open"

    @patch("subprocess.run")
    def test_macos_passes_resolved_path_string(self, mock_run):
        with patch("sys.platform", "darwin"):
            open_file(Path("/tmp/test.pdf"))
        cmd = mock_run.call_args[0][0]
        assert isinstance(cmd[1], str)

    @patch("subprocess.run")
    def test_macos_uses_check_true(self, mock_run):
        with patch("sys.platform", "darwin"):
            open_file(Path("/tmp/test.pdf"))
        assert mock_run.call_args.kwargs.get("check") is True

    @patch("subprocess.run")
    def test_linux_uses_xdg_open(self, mock_run):
        with patch("sys.platform", "linux"):
            open_file(Path("/tmp/test.pdf"))
        cmd = mock_run.call_args[0][0]
        assert cmd[0] == "xdg-open"

    @patch("subprocess.run")
    def test_linux_uses_check_true(self, mock_run):
        with patch("sys.platform", "linux"):
            open_file(Path("/tmp/test.pdf"))
        assert mock_run.call_args.kwargs.get("check") is True

    def test_windows_uses_startfile(self):
        with patch("sys.platform", "win32"):
            with patch("os.startfile", create=True) as mock_startfile:
                open_file(Path("/tmp/test.pdf"))
        mock_startfile.assert_called_once()
