import string

from src.models import JobFitResult
from src.prompts import COVER_LETTER_PROMPT, RANKING_PROMPT


def _placeholder_names(template: str) -> set:
    return {name for _, name, _, _ in string.Formatter().parse(template) if name}


class TestRankingPrompt:
    def test_format_with_valid_inputs(self):
        result = RANKING_PROMPT.format(
            resume="My resume", job_posting="Job description"
        )
        assert "My resume" in result
        assert "Job description" in result

    def test_contains_expected_placeholder_names(self):
        assert _placeholder_names(RANKING_PROMPT) == {"resume", "job_posting"}

    def test_mentions_job_fit_evaluation(self):
        assert (
            "evaluate" in RANKING_PROMPT.lower()
            or "evaluation" in RANKING_PROMPT.lower()
        )

    def test_is_nonempty(self):
        assert len(RANKING_PROMPT.strip()) > 0


class TestCoverLetterPrompt:
    def _sample_fit(self):
        return JobFitResult(
            fit_score=8,
            company="Acme",
            role="Engineer",
            summary="Great match",
            strengths=["Python"],
            concerns=[],
            missing_keywords=[],
        )

    def test_format_with_valid_inputs(self):
        result = COVER_LETTER_PROMPT.format(
            resume="My resume",
            job_posting="Job description",
            fit_result=self._sample_fit(),
            candidate_name="Test User",
        )
        assert "My resume" in result
        assert "Job description" in result

    def test_contains_expected_placeholder_names(self):
        assert _placeholder_names(COVER_LETTER_PROMPT) == {
            "resume",
            "job_posting",
            "fit_result",
            "candidate_name",
        }

    def test_instructs_sign_off_with_name_placeholder(self):
        assert "{candidate_name}" in COVER_LETTER_PROMPT

    def test_instructs_greeting(self):
        assert "Dear Hiring Manager" in COVER_LETTER_PROMPT

    def test_is_nonempty(self):
        assert len(COVER_LETTER_PROMPT.strip()) > 0
