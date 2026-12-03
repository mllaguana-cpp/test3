TEMPLATES = {
    "classic": {"name": "Classic", "desc": "Centered header with clean section rules. Safe for any industry."},
    "modern": {"name": "Modern", "desc": "Navy header band with a bold name. Good for tech and creative roles."},
    "compact": {"name": "Compact", "desc": "Two columns with a navy sidebar. Fits a lot on one page."},
}


def sample():
    return {
        "name": "Alex Morgan",
        "title": "Marketing Coordinator",
        "email": "alex.morgan@email.com",
        "phone": "(555) 123-4567",
        "location": "San Jose, CA",
        "link": "linkedin.com/in/alexmorgan",
        "summary": "Marketing coordinator with 3 years of experience running email and social campaigns. "
                   "Skilled at turning data into clear next steps for small teams.",
        "skills": ["Campaign planning", "Google Analytics", "Copywriting", "HubSpot", "Excel"],
        "experience": [
            {"role": "Marketing Coordinator", "company": "Brightside Co.", "dates": "Jun 2023 - Present",
             "bullets": ["Grew newsletter subscribers 40% in 12 months through targeted campaigns.",
                         "Built weekly reporting dashboards used by the leadership team."]},
            {"role": "Marketing Intern", "company": "Northwind Labs", "dates": "Jan 2022 - May 2023",
             "bullets": ["Drafted 60+ social posts and tracked engagement across 4 channels."]},
        ],
        "education": [{"school": "San Jose State University", "degree": "B.A. Communications", "dates": "2019 - 2023"}],
    }


def from_form(f):
    def rows(*keys):
        cols = [f.getlist(k) for k in keys]
        return [dict(zip(keys, vals)) for vals in zip(*cols)]

    jobs = []
    for r in rows("exp_role", "exp_company", "exp_dates", "exp_bullets"):
        if r["exp_role"].strip() or r["exp_company"].strip():
            jobs.append({
                "role": r["exp_role"].strip(), "company": r["exp_company"].strip(),
                "dates": r["exp_dates"].strip(),
                "bullets": [b.strip() for b in r["exp_bullets"].splitlines() if b.strip()],
            })
    edu = []
    for r in rows("edu_school", "edu_degree", "edu_dates"):
        if r["edu_school"].strip():
            edu.append({"school": r["edu_school"].strip(), "degree": r["edu_degree"].strip(),
                        "dates": r["edu_dates"].strip()})
    return {
        "name": f.get("name", "").strip(), "title": f.get("title", "").strip(),
        "email": f.get("email", "").strip(), "phone": f.get("phone", "").strip(),
        "location": f.get("location", "").strip(), "link": f.get("link", "").strip(),
        "summary": f.get("summary", "").strip(),
        "skills": [s.strip() for s in f.get("skills", "").split(",") if s.strip()],
        "experience": jobs, "education": edu,
    }
