import pytest
from pydantic import ValidationError

from src.models import CoverLetterResult, JobFitResult


class TestJobFitResult:
    def _valid_kwargs(self, **overrides):
        base = dict(
            fit_score=7.5,
            company="Acme Corp",
            role="Senior Engineer",
            summary="Good fit",
            strengths=["Python", "APIs"],
            concerns=["Travel required"],
            missing_keywords=["Kubernetes"],
        )
        return {**base, **overrides}

    def test_valid_creation(self):
        result = JobFitResult(**self._valid_kwargs())
        assert result.fit_score == 7.5
        assert result.company == "Acme Corp"
        assert result.role == "Senior Engineer"
        assert result.summary == "Good fit"
        assert result.strengths == ["Python", "APIs"]

    def test_fit_score_at_lower_bound(self):
        result = JobFitResult(**self._valid_kwargs(fit_score=0))
        assert result.fit_score == 0

    def test_fit_score_at_upper_bound(self):
        result = JobFitResult(**self._valid_kwargs(fit_score=10))
        assert result.fit_score == 10

    def test_fit_score_fractional(self):
        result = JobFitResult(**self._valid_kwargs(fit_score=6.5))
        assert result.fit_score == 6.5

    def test_fit_score_below_zero_raises(self):
        with pytest.raises(ValidationError):
            JobFitResult(**self._valid_kwargs(fit_score=-0.1))

    def test_fit_score_above_ten_raises(self):
        with pytest.raises(ValidationError):
            JobFitResult(**self._valid_kwargs(fit_score=10.1))

    def test_missing_company_raises(self):
        kwargs = self._valid_kwargs()
        del kwargs["company"]
        with pytest.raises(ValidationError):
            JobFitResult(**kwargs)

    def test_missing_role_raises(self):
        kwargs = self._valid_kwargs()
        del kwargs["role"]
        with pytest.raises(ValidationError):
            JobFitResult(**kwargs)

    def test_missing_summary_raises(self):
        kwargs = self._valid_kwargs()
        del kwargs["summary"]
        with pytest.raises(ValidationError):
            JobFitResult(**kwargs)

    def test_missing_fit_score_raises(self):
        kwargs = self._valid_kwargs()
        del kwargs["fit_score"]
        with pytest.raises(ValidationError):
            JobFitResult(**kwargs)

    def test_empty_lists_allowed(self):
        result = JobFitResult(
            **self._valid_kwargs(strengths=[], concerns=[], missing_keywords=[])
        )
        assert result.strengths == []
        assert result.concerns == []
        assert result.missing_keywords == []

    def test_serialization_round_trip(self):
        original = JobFitResult(**self._valid_kwargs())
        data = original.model_dump()
        restored = JobFitResult(**data)
        assert restored == original

    def test_model_dump_contains_all_fields(self):
        result = JobFitResult(**self._valid_kwargs())
        data = result.model_dump()
        assert set(data.keys()) == {
            "fit_score",
            "company",
            "role",
            "summary",
            "strengths",
            "concerns",
            "missing_keywords",
        }


class TestCoverLetterResult:
    def _valid_kwargs(self, **overrides):
        base = dict(
            company="Acme Corp",
            role="Senior Engineer",
            letter="Dear Hiring Manager,\n\nI am writing...\n\nCorwin Brown",
        )
        return {**base, **overrides}

    def test_valid_creation(self):
        result = CoverLetterResult(**self._valid_kwargs())
        assert result.company == "Acme Corp"
        assert result.role == "Senior Engineer"
        assert "Dear Hiring Manager" in result.letter

    def test_missing_company_raises(self):
        kwargs = self._valid_kwargs()
        del kwargs["company"]
        with pytest.raises(ValidationError):
            CoverLetterResult(**kwargs)

    def test_missing_role_raises(self):
        kwargs = self._valid_kwargs()
        del kwargs["role"]
        with pytest.raises(ValidationError):
            CoverLetterResult(**kwargs)

    def test_missing_letter_raises(self):
        kwargs = self._valid_kwargs()
        del kwargs["letter"]
        with pytest.raises(ValidationError):
            CoverLetterResult(**kwargs)

    def test_serialization_round_trip(self):
        original = CoverLetterResult(**self._valid_kwargs())
        data = original.model_dump()
        restored = CoverLetterResult(**data)
        assert restored == original

    def test_model_dump_contains_all_fields(self):
        result = CoverLetterResult(**self._valid_kwargs())
        data = result.model_dump()
        assert set(data.keys()) == {"company", "role", "letter"}
