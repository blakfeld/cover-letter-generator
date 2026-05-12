RANKING_REPORT_TEMPLATE = """
# {company}

*{role}*

**Overall Ranking:** {fit_score}/10

## Summary

{summary}

## Strengths

{strengths}

## Concerns

{concerns}

## Missing Keywords

{missing_keywords}

"""

PDF_HTML = """
<!doctype html>
<html>
<head>
    <meta charset="utf-8">
    <style>
    body {{
        font-family: "Proxima Nova", system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        max-width: 800px;
        margin: 48px auto;
        line-height: 1.5;
        font-size: 14px;
    }}

    code {{
        background: #f3f3f3;
        padding: 2px 4px;
        border-radius: 4px;
    }}

    pre {{
        background: #f3f3f3;
        padding: 16px;
        border-radius: 8px;
        overflow-x: auto;
    }}

    h1, h2, h3 {{
        margin-top: 1.5em;
    }}
    </style>
</head>
<body>
    {html}
</body>
</html>
"""
