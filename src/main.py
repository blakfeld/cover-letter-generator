import sys
from pathlib import Path

import pyperclip
from dotenv import load_dotenv
from typer import Typer
from yaspin import yaspin

load_dotenv()

from src.ai import rank_job, generate_cover_letter
from src.renderer import markdown_to_pdf, open_file, prettier_lists
from src.templates import RANKING_REPORT_TEMPLATE


RESUME = Path("resume.md")
COVER_LETTER_PATH = Path.home() / "Desktop" / "Cover Letters"

app = Typer()


@app.command()
def run():
    _ = input("Copy the Job Posting to your clipboard and press Enter ")
    print()

    job_posting = pyperclip.paste()
    resume = _resume()

    with yaspin(text="Ranking..."):
        ranking = rank_job(
            resume=resume,
            job_posting=job_posting
        )

        report = RANKING_REPORT_TEMPLATE.format(
            company=ranking.company,
            role=ranking.role,
            fit_score=ranking.fit_score,
            summary=ranking.summary,
            strengths=prettier_lists(ranking.strengths),
            concerns=prettier_lists(ranking.concerns),
            missing_keywords=prettier_lists(ranking.missing_keywords),
        )

    rendered_report_path = markdown_to_pdf(report)
    open_file(rendered_report_path)
    
    should_proceed = input("\nGenerate Coverletter?: [Y\\n] ") or "y"
    if should_proceed.lower() != "y":
        return

    with yaspin(text="Generating..."):
        cover_letter = generate_cover_letter(
            resume=resume,
            job_posting=job_posting,
            fit_result=ranking
        )

    cover_letter_path = COVER_LETTER_PATH / f"{ranking.company}-{ranking.role}.pdf"
    rendered_cover_letter_path = markdown_to_pdf(cover_letter.letter, cover_letter_path)
    open_file(rendered_cover_letter_path)


def _resume():
    return RESUME.read_text()


if __name__ == "__main__":
    app()
