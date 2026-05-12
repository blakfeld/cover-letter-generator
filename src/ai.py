import os

from openai import OpenAI

from src.models import CoverLetterResult, JobFitResult
from src.prompts import COVER_LETTER_PROMPT, RANKING_PROMPT

AI_MODEL = "gpt-5.1"
CANDIDATE_NAME = os.environ.get("CANDIDATE_NAME", "Corwin Brown")

client = OpenAI()


def rank_job(resume: str, job_posting: str) -> JobFitResult:
    prompt = RANKING_PROMPT.format(resume=resume, job_posting=job_posting)
    resp = client.responses.parse(
        model=AI_MODEL, input=prompt, text_format=JobFitResult
    )
    result = resp.output_parsed

    return result


def generate_cover_letter(
    resume: str,
    job_posting: str,
    fit_result: JobFitResult,
) -> CoverLetterResult:
    prompt = COVER_LETTER_PROMPT.format(
        resume=resume,
        job_posting=job_posting,
        fit_result=fit_result,
        candidate_name=CANDIDATE_NAME,
    )
    resp = client.responses.parse(
        model=AI_MODEL, input=prompt, text_format=CoverLetterResult
    )
    result = resp.output_parsed

    return result

    pass
