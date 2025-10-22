# cover_generator.py
from jinja2 import Template

COVER_TEMPLATE = """
Hi {{ hiring_manager or 'Hiring Team' }},

I’m Akash Kumar — a Data Scientist with ~1.8 years of experience in building end-to-end ML solutions using Python, SQL, and scikit-learn. I saw the opening for **{{ title }}** at **{{ company }}** and I believe my background in {{ top_skills }} and delivering measurable improvements (for example: {{ example_impact }}) will help your team.

A quick summary:
- Role: {{ title }}
- Relevant experience: {{ years_experience }} years (Python, SQL, feature engineering, model building)
- Why fit: {{ why_fit }}

I’d love to discuss how I can contribute to your team.

Thanks,
Akash Kumar
LinkedIn: <your-linkedin>
Email: <your-email>
"""

def make_cover(job, overrides=None):
    overrides = overrides or {}
    ctx = {
        "hiring_manager": overrides.get("hiring_manager"),
        "title": job.get('title','Data Scientist'),
        "company": job.get('company',''),
        "top_skills": "Python, SQL, ML, feature engineering",
        "example_impact": "improving model precision and delivering insights to stakeholders",
        "years_experience": "1.8",
        "why_fit": "I have shipped end-to-end models and communicated results to stakeholders"
    }
    ctx.update(overrides)
    template = Template(COVER_TEMPLATE)
    return template.render(**ctx)
