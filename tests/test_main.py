from pathlib import Path
from unittest.mock import patch

from src.models import CoverLetterResult, JobFitResult

SAMPLE_FIT = JobFitResult(
    fit_score=8.0,
    company="Acme Corp",
    role="Senior Engineer",
    summary="Good fit",
    strengths=["Python", "APIs"],
    concerns=["Travel"],
    missing_keywords=["Kubernetes"],
)

SAMPLE_COVER_LETTER = CoverLetterResult(
    company="Acme Corp",
    role="Senior Engineer",
    letter="Dear Hiring Manager,\n\nI am writing...\n\nCorwin Brown",
)


class TestResume:
    def test_reads_resume_file_contents(self, tmp_path):
        content = "# Corwin Brown\nSoftware Engineer"
        resume_file = tmp_path / "resume.md"
        resume_file.write_text(content)

        with patch("src.main.RESUME", resume_file):
            from src.main import _resume

            result = _resume()

        assert result == content

    def test_returns_string(self, tmp_path):
        (tmp_path / "resume.md").write_text("content")
        with patch("src.main.RESUME", tmp_path / "resume.md"):
            from src.main import _resume

            assert isinstance(_resume(), str)


class TestRun:
    """Tests for the main run() CLI command."""

    def _run_with_mocks(
        self,
        input_responses=None,
        clipboard_content="job posting",
        fit_result=SAMPLE_FIT,
        cover_letter=SAMPLE_COVER_LETTER,
        pdf_path=Path("/tmp/report.pdf"),
    ):
        """Helper that runs run() with all external dependencies mocked."""
        if input_responses is None:
            input_responses = ["", "n"]

        patches = [
            patch("builtins.input", side_effect=input_responses),
            patch("src.main.pyperclip.paste", return_value=clipboard_content),
            patch("src.main.rank_job", return_value=fit_result),
            patch("src.main.generate_cover_letter", return_value=cover_letter),
            patch("src.main.markdown_to_pdf", return_value=pdf_path),
            patch("src.main.open_file"),
            patch("src.main._resume", return_value="resume content"),
            patch("src.main.yaspin"),
        ]

        mocks = {}
        for p in patches:
            mock = p.start()
            name = p.attribute
            mocks[name] = mock

        from src.main import run

        try:
            run()
        finally:
            for p in patches:
                p.stop()

        return mocks

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="job posting content")
    @patch("builtins.input", side_effect=["", "n"])
    def test_reads_job_posting_from_clipboard(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        mock_rank.assert_called_once_with(
            resume="resume content", job_posting="job posting content"
        )

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "n"])
    def test_opens_ranking_report_pdf(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        mock_open.assert_any_call(Path("/tmp/report.pdf"))

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.generate_cover_letter", return_value=SAMPLE_COVER_LETTER)
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "n"])
    def test_skips_cover_letter_when_user_declines(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_cover,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        mock_cover.assert_not_called()

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.generate_cover_letter", return_value=SAMPLE_COVER_LETTER)
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "y"])
    def test_generates_cover_letter_when_user_confirms(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_cover,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        mock_cover.assert_called_once_with(
            resume="resume content",
            job_posting="posting",
            fit_result=SAMPLE_FIT,
        )

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.generate_cover_letter", return_value=SAMPLE_COVER_LETTER)
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", ""])
    def test_empty_answer_defaults_to_generating_cover_letter(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_cover,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        mock_cover.assert_called_once()

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.generate_cover_letter", return_value=SAMPLE_COVER_LETTER)
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "Y"])
    def test_uppercase_y_also_generates_cover_letter(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_cover,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        mock_cover.assert_called_once()

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/cover.pdf"))
    @patch("src.main.generate_cover_letter", return_value=SAMPLE_COVER_LETTER)
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "y"])
    def test_cover_letter_pdf_filename_includes_company_and_role(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_cover,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        cover_letter_pdf_call = mock_pdf.call_args_list[1]
        output_path = cover_letter_pdf_call[0][1]
        assert "Acme Corp" in str(output_path)
        assert "Senior Engineer" in str(output_path)

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/cover.pdf"))
    @patch("src.main.generate_cover_letter", return_value=SAMPLE_COVER_LETTER)
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "y"])
    def test_cover_letter_pdf_is_opened(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_cover,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        assert mock_open.call_count == 2

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "n"])
    def test_ranking_report_includes_fit_score(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        md_content = mock_pdf.call_args_list[0][0][0]
        assert "8.0/10" in md_content

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "n"])
    def test_ranking_report_includes_company_name(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        md_content = mock_pdf.call_args_list[0][0][0]
        assert "Acme Corp" in md_content

    @patch("src.main.yaspin")
    @patch("src.main._resume", return_value="resume content")
    @patch("src.main.open_file")
    @patch("src.main.markdown_to_pdf", return_value=Path("/tmp/report.pdf"))
    @patch("src.main.rank_job", return_value=SAMPLE_FIT)
    @patch("src.main.pyperclip.paste", return_value="posting")
    @patch("builtins.input", side_effect=["", "n"])
    def test_ranking_report_includes_strengths(
        self,
        mock_input,
        mock_paste,
        mock_rank,
        mock_pdf,
        mock_open,
        mock_resume,
        mock_spinner,
    ):
        from src.main import run

        run()
        md_content = mock_pdf.call_args_list[0][0][0]
        assert "Python" in md_content
        assert "APIs" in md_content
