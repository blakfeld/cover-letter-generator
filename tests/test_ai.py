from unittest.mock import MagicMock, patch

from src.ai import generate_cover_letter, rank_job
from src.models import CoverLetterResult, JobFitResult


def _sample_fit(**overrides):
    kwargs = dict(
        fit_score=8.0,
        company="Acme Corp",
        role="Senior Engineer",
        summary="Good fit",
        strengths=["Python"],
        concerns=[],
        missing_keywords=[],
    )
    kwargs.update(overrides)
    return JobFitResult(**kwargs)


class TestRankJob:
    @patch("src.ai.client")
    def test_returns_output_parsed(self, mock_client):
        expected = _sample_fit()
        mock_client.responses.parse.return_value = MagicMock(output_parsed=expected)

        result = rank_job("resume text", "job posting text")

        assert result is expected

    @patch("src.ai.client")
    def test_calls_responses_parse(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=_sample_fit()
        )

        rank_job("resume", "posting")

        mock_client.responses.parse.assert_called_once()

    @patch("src.ai.client")
    def test_prompt_includes_resume(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=_sample_fit()
        )

        rank_job("UNIQUE_RESUME_CONTENT", "posting")

        prompt = mock_client.responses.parse.call_args.kwargs["input"]
        assert "UNIQUE_RESUME_CONTENT" in prompt

    @patch("src.ai.client")
    def test_prompt_includes_job_posting(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=_sample_fit()
        )

        rank_job("resume", "UNIQUE_JOB_POSTING_CONTENT")

        prompt = mock_client.responses.parse.call_args.kwargs["input"]
        assert "UNIQUE_JOB_POSTING_CONTENT" in prompt

    @patch("src.ai.client")
    def test_uses_job_fit_result_as_text_format(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=_sample_fit()
        )

        rank_job("resume", "posting")

        assert (
            mock_client.responses.parse.call_args.kwargs["text_format"] == JobFitResult
        )

    @patch("src.ai.client")
    def test_passes_ai_model(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=_sample_fit()
        )

        rank_job("resume", "posting")

        assert "model" in mock_client.responses.parse.call_args.kwargs


class TestGenerateCoverLetter:
    def _sample_cover_letter(self):
        return CoverLetterResult(
            company="Acme Corp",
            role="Senior Engineer",
            letter="Dear Hiring Manager,\n\nGreat role.\n\nCorwin Brown",
        )

    @patch("src.ai.client")
    def test_returns_output_parsed(self, mock_client):
        expected = self._sample_cover_letter()
        mock_client.responses.parse.return_value = MagicMock(output_parsed=expected)

        result = generate_cover_letter("resume", "posting", _sample_fit())

        assert result is expected

    @patch("src.ai.client")
    def test_calls_responses_parse(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=self._sample_cover_letter()
        )

        generate_cover_letter("resume", "posting", _sample_fit())

        mock_client.responses.parse.assert_called_once()

    @patch("src.ai.client")
    def test_uses_cover_letter_result_as_text_format(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=self._sample_cover_letter()
        )

        generate_cover_letter("resume", "posting", _sample_fit())

        assert (
            mock_client.responses.parse.call_args.kwargs["text_format"]
            == CoverLetterResult
        )

    @patch("src.ai.client")
    def test_prompt_includes_resume(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=self._sample_cover_letter()
        )

        generate_cover_letter("UNIQUE_RESUME_TEXT", "posting", _sample_fit())

        prompt = mock_client.responses.parse.call_args.kwargs["input"]
        assert "UNIQUE_RESUME_TEXT" in prompt

    @patch("src.ai.client")
    def test_prompt_includes_job_posting(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=self._sample_cover_letter()
        )

        generate_cover_letter("resume", "UNIQUE_POSTING_TEXT", _sample_fit())

        prompt = mock_client.responses.parse.call_args.kwargs["input"]
        assert "UNIQUE_POSTING_TEXT" in prompt

    @patch("src.ai.client")
    def test_prompt_includes_fit_result(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=self._sample_cover_letter()
        )
        fit = _sample_fit(company="UNIQUE_COMPANY_XYZ")

        generate_cover_letter("resume", "posting", fit)

        prompt = mock_client.responses.parse.call_args.kwargs["input"]
        assert "UNIQUE_COMPANY_XYZ" in prompt

    @patch("src.ai.client")
    def test_passes_ai_model(self, mock_client):
        mock_client.responses.parse.return_value = MagicMock(
            output_parsed=self._sample_cover_letter()
        )

        generate_cover_letter("resume", "posting", _sample_fit())

        assert "model" in mock_client.responses.parse.call_args.kwargs
