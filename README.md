# job-tool

[![CI](https://github.com/blakfeld/cover-letter-generator/actions/workflows/ci.yml/badge.svg)](https://github.com/blakfeld/cover-letter-generator/actions/workflows/ci.yml)

A command-line tool that reads a job posting from your clipboard, scores it against your resume, and optionally writes a tailored cover letter — all powered by OpenAI.

**What it does:**

1. You copy a job posting to your clipboard
2. The tool scores the role against your resume (0–10) and opens a PDF report with strengths, concerns, and missing keywords
3. You decide whether to generate a cover letter; if yes, it writes one and saves the PDF to your Desktop

---

## Prerequisites

Before you start, you need three things:

- **Python 3.10 or later** — check with `python3 --version`. If you need to install it, download it from [python.org](https://www.python.org/downloads/).
- **uv** — the package manager this project uses. Install it with:
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```
  Then close and reopen your terminal so the `uv` command is available.
- **An OpenAI API key** — you need a paid OpenAI account. Get a key at [platform.openai.com/api-keys](https://platform.openai.com/api-keys). Keep this somewhere safe; you'll need it in the next step.

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/job-tool.git
cd job-tool
```

### 2. Install dependencies

```bash
uv sync
```

This creates a `.venv` folder with everything the tool needs. It only needs to be run once.

### 3. Create your environment file

Create a file called `.env` in the project folder (the same folder as `pyproject.toml`):

```bash
touch .env
```

Open it in any text editor and add your OpenAI API key:

```
OPENAI_API_KEY=sk-...your-key-here...
```

If you want cover letters signed with a different name than the default, also add:

```
CANDIDATE_NAME=Your Full Name
```

If `CANDIDATE_NAME` is not set, cover letters will be signed **Corwin Brown**.

> **Security note:** The `.env` file contains your API key and is already listed in `.gitignore`. Never commit it or share it.

### 4. Add your resume

Replace the contents of `resume.md` (in the project root) with your own resume. The file uses standard Markdown — headings, bullet points, and bold text all work. The more detail you include, the better the analysis.

---

## Usage

### Running the tool

```bash
uv run python -m src.main
```

The tool will:

1. **Prompt you** to copy the job posting to your clipboard, then press Enter
2. **Score the role** against your resume — a spinner appears while it thinks
3. **Open a PDF report** with:
   - A fit score out of 10
   - A plain-English summary
   - Your strengths for this role
   - Concerns or gaps
   - Missing keywords from the posting
4. **Ask** if you want a cover letter
   - Press **Enter** or type **y** to generate one
   - Type **n** to exit
5. **Save the cover letter** PDF to `~/Desktop/Cover Letters/CompanyName-RoleName.pdf` and open it

### Example session

```
Copy the Job Posting to your clipboard and press Enter

⠸ Ranking...

[PDF report opens automatically]

Generate Coverletter?: [Y\n]

[Cover letter PDF saved to Desktop and opened]
```

---

## Configuration

All configuration lives in the `.env` file:

| Variable | Required | Description |
|---|---|---|
| `OPENAI_API_KEY` | Yes | Your OpenAI API key |
| `CANDIDATE_NAME` | No | Name used to sign cover letters (default: `Corwin Brown`) |

---

## Development

### Install dev dependencies

```bash
uv sync --extra dev
```

### Run tests

```bash
uv run pytest tests/
```

### Lint and format

```bash
# Check formatting
uv run ruff format --check src/ tests/

# Apply formatting
uv run ruff format src/ tests/

# Lint
uv run ruff check src/ tests/

# Auto-fix lint issues
uv run ruff check --fix src/ tests/
```

### Pre-commit hook

The repo ships a pre-commit hook that runs format check, lint, and tests before every commit. To activate it:

```bash
git config core.hooksPath .githooks
```

After that, every `git commit` will automatically run all three checks. If any check fails, the commit is blocked and the output tells you what to fix.

### CI

GitHub Actions runs the same checks on every push and pull request. See `.github/workflows/ci.yml`.

---

## Troubleshooting

**`command not found: uv`**
Close and reopen your terminal after installing uv, or follow the [uv install docs](https://docs.astral.sh/uv/getting-started/installation/).

**`Error: OPENAI_API_KEY not set`**
Make sure your `.env` file exists in the project root and contains `OPENAI_API_KEY=sk-...`. The `.env` file must be in the same directory where you run the command.

**`pyperclip could not find a copy/paste mechanism`** (Linux only)
Install `xclip` or `xsel`:
```bash
sudo apt install xclip
```

**The PDF doesn't open automatically**
The tool uses `open` (macOS), `xdg-open` (Linux), or `os.startfile` (Windows) to open PDFs. Make sure you have a PDF viewer installed and associated with `.pdf` files.

**Cover letters always say "Corwin Brown"**
Add `CANDIDATE_NAME=Your Name` to your `.env` file.
