import string

from src.templates import PDF_HTML, RANKING_REPORT_TEMPLATE


def _placeholder_names(template: str) -> set:
    return {name for _, name, _, _ in string.Formatter().parse(template) if name}


class TestRankingReportTemplate:
    def _format(self, **overrides):
        defaults = dict(
            company="Acme Corp",
            role="Senior Engineer",
            fit_score=8.5,
            summary="Great fit",
            strengths="  * Python\n  * APIs",
            concerns="  * Travel required",
            missing_keywords="  * Kubernetes",
        )
        return RANKING_REPORT_TEMPLATE.format(**{**defaults, **overrides})

    def test_includes_company(self):
        assert "Acme Corp" in self._format()

    def test_includes_role(self):
        assert "Senior Engineer" in self._format()

    def test_includes_fit_score(self):
        assert "8.5/10" in self._format()

    def test_includes_summary(self):
        assert "Great fit" in self._format()

    def test_includes_strengths(self):
        assert "Python" in self._format()

    def test_includes_section_headers(self):
        result = self._format()
        assert "## Summary" in result
        assert "## Strengths" in result
        assert "## Concerns" in result
        assert "## Missing Keywords" in result

    def test_expected_placeholder_names(self):
        assert _placeholder_names(RANKING_REPORT_TEMPLATE) == {
            "company",
            "role",
            "fit_score",
            "summary",
            "strengths",
            "concerns",
            "missing_keywords",
        }

    def test_empty_list_sections_render(self):
        result = self._format(strengths="", concerns="", missing_keywords="")
        assert "## Strengths" in result


class TestPdfHtml:
    def test_includes_injected_html(self):
        result = PDF_HTML.format(html="<p>Hello world</p>")
        assert "<p>Hello world</p>" in result

    def test_is_valid_html_document(self):
        result = PDF_HTML.format(html="")
        assert "<!doctype html>" in result
        assert "<html>" in result
        assert "</html>" in result
        assert "<body>" in result
        assert "</body>" in result

    def test_contains_css_styles(self):
        result = PDF_HTML.format(html="")
        assert "font-family" in result
        assert "max-width: 800px" in result

    def test_expected_placeholder_names(self):
        assert _placeholder_names(PDF_HTML) == {"html"}

    def test_empty_html_renders_without_error(self):
        result = PDF_HTML.format(html="")
        assert result  # non-empty
