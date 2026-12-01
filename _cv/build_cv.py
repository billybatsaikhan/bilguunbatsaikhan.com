"""Build the CV page (cv.qmd) and the downloadable PDF from one source.

Edit the data below, then run from the repo root:

    python3 _cv/build_cv.py

It writes cv.qmd (the website page) and files/Bilguun_Batsaikhan_CV.pdf
(via `quarto typst compile`). Commit both, then `quarto publish gh-pages`.

Layout and voice follow Billy's own 2025 CV: each project opens with a bold
name and one line on what he built and why, then the details, then "Impact:".
Newest projects first, no dates on projects.
"""

import html
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent

NAME = "Billy Batsaikhan"
HEADLINE = "Applied Scientist @Amazon JP"
EMAIL = "bilguunbatsaikhan88@gmail.com"
SITE = "https://www.bilguunbatsaikhan.com"
PDF_NAME = "Bilguun_Batsaikhan_CV.pdf"

# Each project: (name, one-line overview, [bullets]). A bullet starting with
# "Impact:" gets the label in bold.
EXPERIENCE = [
    {
        "org": "Amazon Japan G.K.",
        "place": "Tokyo, Japan",
        "role": "Applied Scientist, Japan Consumer Innovation",
        "dates": "January 2022 – Present",
        "projects": [
            ("Deal demand forecasting",
             "Owning demand forecasting for deal events (e.g. Prime Day) in Japan’s fashion category, which "
             "buyers use to commit inventory months ahead.",
             [
                 "Showed the central forecast under-predicted the largest events by 35–65% one to ten weeks out, "
                 "and traced idle stock to manual commit buys that use no forecast at all.",
                 "Built a LightGBM + foundation-model (TimesFM, Chronos) ensemble, tuned by an autonomous agent "
                 "loop against a sealed holdout under a fixed compute budget.",
                 "Impact: demand forecasting became the lead modelling focus of a high-priority org goal; gave buyers "
                 "my forecasts beside the existing ones for ~730K products ahead of a major sale event.",
             ]),
            ("Causal deal recommendations served through AI agents",
             "Researched and built a causal model (causal forests, EconML) estimating the incremental sales of a "
             "deal for each product segment, so category managers fund deals that grow sales rather than deals "
             "that would have sold anyway.",
             [
                 "Showed the incumbent model was effectively a sales ranking (0.997 rank correlation with sales, "
                 "against 0.22 for the new model) and corrected for how managers pick deals.",
                 "Designed a deal portfolio optimiser (causal lift + integer programming under budget and margin), "
                 "capturing ~11% more sales than popularity ranking offline.",
                 "Impact: shipped to category managers’ AI assistants through an internal MCP server for ~590K "
                 "products; presented it to business teams in Japanese.",
             ]),
            ("GenAI promotion insights for vendors",
             "Initiated and built an LLM agent (Strands, Claude Sonnet) that turns promotion data into insights "
             "for vendors in Vendor Central, starting with which campaigns won them new customers.",
             [
                 "Designed its evaluation (golden test set, LLM-as-judge rubrics, a no-code prompt testing app) and "
                 "the fix plan that makes every insight match Vendor Central’s own numbers.",
                 "Impact: the production pipeline runs on that plan, scaled from 18 pilot vendors to every assigned "
                 "vendor, and is now owned by engineering.",
             ]),
            ("Causal impact estimation for vendor promotion programs",
             "Researched and built Double ML causal models estimating the 90-day incremental sales of Amazon "
             "vendor programs (e.g. Subscribe & Save coupons and discounts), powering the recommendations vendors "
             "in the US and Japan use to decide which promotions to invest in.",
             [
                 "Diagnosed and fixed a SUTVA violation in the production pipeline, turning several null program "
                 "effects significant; built the new feature store (+20pp vendor coverage in NA, +16pp in Japan).",
                 "Coordinated PMs, scientists and engineers across the US and Japan; secured headcount for 2 "
                 "applied scientists and 2 software engineers by sizing how many more programs faster onboarding "
                 "unlocks.",
                 "Impact: launched 2 Subscribe & Save programs in the US and Japan, the first with recommendations "
                 "at the discount level.",
             ]),
            ("Ultra-fast delivery demand forecasting & selection",
             "Led science for the launch of an under-2-hour delivery service in Tokyo, owning the selection, "
             "catalogue matching and demand forecasting that decide what each new fulfilment centre stocks.",
             [
                 "Designed Japan’s first zip-code-level demand forecast by redistributing regional forecasts, plus "
                 "an XGBoost quantile model for new items with no sales history (52% SMAPE).",
                 "Built offline-to-online product matching (JAN codes, pack-size checks, price guardrail) at 72% "
                 "accuracy, and automated selection with storage, hazmat and profitability rules.",
                 "Impact: launched in January 2025; caught over-forecasting in pilot zip codes and shipped a demand "
                 "recalibration.",
             ]),
            ("Search regionalisation & fast-delivery discovery",
             "Designed Japan’s locality signal for search ranking to steer customers towards inventory fulfilled "
             "close to them, under a company-wide initiative to cut cost-to-serve.",
             [
                 "Defined Japan-specific distance tiers from shipping data and fulfilment-centre locations; owned "
                 "experiment design, model training and integration to production across 2 A/B tests.",
                 "Showed only 31.5% of orders shipped from the closest fulfilment centre and that fast is not close "
                 "in Japan, which fed fulfilment-system changes.",
                 "Impact: the locality-aware ranker now serves all JP customers ($44M annualised search sales); my "
                 "definition of fast delivery triggered widgets in AU, MX & EU5 ($36.7M in sales over 28 days).",
             ]),
            ("Smart Defaulting",
             "Led the design and end-to-end deployment of Japan’s first ML checkout delivery-defaulting system "
             "with a US scientist, replacing hundreds of static rules.",
             [
                 "Built an XGBoost model with real-time inference on SageMaker, CI/CD, feature-drift monitoring and "
                 "a retraining policy; set the launch threshold by simulation within capacity limits.",
                 "Impact: $28.5M operational profit, 193 ms faster checkout and 32K fewer customer contacts in the "
                 "A/B test; defined a 3-year vision for global ML checkout defaulting.",
             ]),
            ("Science leadership",
             "Raised the science and engineering bar across Japan Consumer Innovation.",
             [
                 "Co-authored the org-wide launch criteria (owned the design doc & review criterion) and taught JP "
                 "retail’s first experimentation workshop.",
                 "Created the team’s shared AI coding-agent skills, now mostly built by colleagues and featured at "
                 "the org all-hands; wrote an ML system design interview kit and mentored new scientists.",
             ]),
        ],
    },
    {
        "org": "Dentsu Inc.",
        "place": "Tokyo, Japan",
        "role": "Data Scientist, Data Technology Center",
        "dates": "April 2019 – December 2021",
        "projects": [
            ("Monalisa",
             "A solution for predicting the click-through rate (CTR) of ad campaigns.",
             [
                 "Built a scalable CTR prediction system (LightGBM + TF Hub embeddings) and a self-serve model "
                 "evaluation tool, now adopted org-wide.",
             ]),
            ("Trend Search",
             "Identified breakout talent 3–6 months ahead of traditional scouting using hybrid social media & TV "
             "signal detection.",
             [
                 "Managed business managers and iteratively built the detection model and a simple UI; doubled "
                 "early finds and signed long-term promotional contracts.",
             ]),
            ("X-STACK",
             "A digital advertising solution predicting customer lifetime value (LTV).",
             [
                 "Led the R&D: validated and built a product recommendation algorithm from an NTT Research paper, "
                 "with an end-to-end pipeline on AWS.",
                 "Impact: became one of Dentsu Digital’s predictive solutions for e-commerce clients.",
             ]),
        ],
    },
]

# (title, venue, credit, one line or None, link or None)
PAPERS = [
    ("From Bounds to Probabilities: Distributional Sensitivity Analysis for Omitted Variable Bias in Causal "
     "Machine Learning", "AMLC 2026, Decision Science Workshop", "Co-author",
     "Turns worst-case omitted-variable-bias bounds for Double ML into the probability an effect keeps its sign; "
     "authored the package and the nonlinear proof.", None),
    ("Accelerated Double Machine Learning", "AMLC 2025", "Co-author",
     "GPU + Ray Double ML, 50x faster than production models and 2x faster than EconML; presented the AMLC 2025 "
     "tutorial with NVIDIA’s RAPIDS team.", None),
    ("Contextual Targeting for Defaulting: Defaulting Scheduled Delivery for Japan Marketplace",
     "Amazon internal conference, 2025", "Author", None, None),
    ("Predicting Talent Breakout Rate using Twitter and TV data", "JSAI, 2021", "Author", None,
     "https://doi.org/10.11517/pjsai.JSAI2020.0_1K3ES202"),
]

EDUCATION = [
    "Bachelor of Computer Science, American University in Bulgaria, Blagoevgrad, Bulgaria",
    "Santa Monica College, California, United States (transferred to American University in Bulgaria)",
]

SKILLS = [
    "Python, Spark-based large-scale data analysis, causal inference (DoubleML, EconML, causal forests), "
    "forecasting (LightGBM, XGBoost, TimesFM, Chronos), deep learning libraries.",
    "LLM agents and evaluation: Claude Code, MCP servers, Strands Agents, LLM-as-judge and golden test sets; "
    "AWS (SageMaker, EMR, Step Functions) and GCP.",
    "Languages: Mongolian (native), English (fluent), Japanese (JLPT N2; presents technical work in Japanese).",
]


def split_impact(text):
    if text.startswith("Impact:"):
        return "Impact:", text[len("Impact:"):].lstrip()
    return None, text


# ---------------------------------------------------------------- HTML page
def h(text):
    return html.escape(text, quote=False)


def build_qmd():
    desc = ("CV of Bilguun (Billy) Batsaikhan, Applied Scientist at Amazon Japan: causal inference, forecasting "
            "and LLM agents in production.")
    out = [
        "---",
        'title: "CV"',
        "open-graph:",
        f'  description: "{desc}"',
        "twitter-card:",
        f'  description: "{desc}"',
        "toc: false",
        "page-layout: article",
        "---",
        "",
        "<!-- Generated by _cv/build_cv.py. Edit that file, not this one. -->",
        "",
        "```{=html}",
        '<div class="cv">',
        f'<div class="cv-head"><div><div class="cv-name">{h(NAME)} <span class="cv-muted">({h(HEADLINE)})</span>'
        f'</div><div class="cv-contact">Email: <a href="mailto:{EMAIL}">{EMAIL}</a></div></div>'
        f'<a class="btn btn-outline-primary btn-sm cv-download" href="files/{PDF_NAME}" download>'
        f'<i class="bi bi-file-earmark-pdf"></i> Download PDF</a></div>',
        '<h2 class="cv-section">Professional experience</h2>',
    ]
    for job in EXPERIENCE:
        out.append(
            f'<div class="cv-entry"><div class="cv-row"><span class="cv-org">{h(job["org"])}</span>'
            f'<span class="cv-place">{h(job["place"])}</span></div>'
            f'<div class="cv-row"><span class="cv-role">{h(job["role"])}</span>'
            f'<span class="cv-dates">{h(job["dates"])}</span></div></div>')
        out.append('<div class="cv-projects">')
        for name, overview, bullets in job["projects"]:
            out.append(f'<p class="cv-project"><strong>{h(name)}:</strong> {h(overview)}</p><ul>')
            for b in bullets:
                label, rest = split_impact(b)
                out.append(f"<li><strong>{label}</strong> {h(rest)}</li>" if label else f"<li>{h(rest)}</li>")
            out.append("</ul>")
        out.append("</div>")
    out.append('<h2 class="cv-section">Papers</h2><ul class="cv-papers">')
    for title, venue, credit, note, link in PAPERS:
        t = f'<a href="{link}">“{h(title)}”</a>' if link else f"“{h(title)}”"
        line = f'<li><span class="cv-paper-title">{t} ({h(venue)}) - {h(credit)}</span>'
        if note:
            line += f'<div class="cv-paper-note">{h(note)}</div>'
        out.append(line + "</li>")
    out.append("</ul>")
    out.append('<h2 class="cv-section">Education</h2><ul>')
    out += [f"<li>{h(e)}</li>" for e in EDUCATION]
    out.append('</ul><h2 class="cv-section">Skills</h2><ul>')
    out += [f"<li>{h(s)}</li>" for s in SKILLS]
    out += ["</ul>", "</div>", "```", ""]
    (ROOT / "cv.qmd").write_text("\n".join(out))


# ---------------------------------------------------------------- Typst PDF
def t(text):
    return re.sub(r'([\\#$*_@<>\[\]`~])', r"\\\1", text)


PREAMBLE = r'''#set document(title: "Billy Batsaikhan CV", author: "Bilguun Batsaikhan")
#set page(paper: "us-letter", margin: (x: 0.75in, y: 0.6in))
#set text(font: "TeX Gyre Termes", size: 10.5pt)
#set par(leading: 0.5em, justify: false, spacing: 0.55em)
#show link: set text(fill: rgb("#1155cc"))
#set list(indent: 0.3em, body-indent: 0.45em, spacing: 0.5em, marker: [•])
#let section(name) = { v(0.75em); text(weight: "bold", underline(upper(name))); v(0.35em) }
#let entry(org, place, role, dates) = {
  block(spacing: 0.4em, [#text(weight: "bold", org) #place])
  block(spacing: 0.4em, grid(columns: (1fr, auto), emph(role), emph(dates)))
}
#let project(name, overview) = block(above: 0.95em, below: 0.45em, [#text(weight: "bold", name + ":") #overview])
'''


def build_typst():
    out = [
        PREAMBLE,
        f'#text(size: 16pt, weight: "bold")[{t(NAME)} ({t(HEADLINE)})] \\',
        f'*Email*: #link("mailto:{EMAIL}")[{t(EMAIL)}] *Writing*: #link("{SITE}")[{t(SITE)}]',
        "#section[Professional experience]",
    ]
    for i, job in enumerate(EXPERIENCE):
        if i:
            out.append("#v(0.5em)")
        head = f'#entry[{t(job["org"])}][{t(job["place"])}][{t(job["role"])}][{t(job["dates"])}]'
        for k, (name, overview, bullets) in enumerate(job["projects"]):
            body = [f"#project[{t(name)}][{t(overview)}]", "#pad(left: 1.1em)["]
            for b in bullets:
                label, rest = split_impact(b)
                body.append(f"- *{label}* {t(rest)}" if label else f"- {t(rest)}")
            body.append("]")
            if k == 0:  # keep the company line with its first project
                out += ["#block(breakable: false)[", head] + body + ["]"]
            else:
                out += ["#block(breakable: false, above: 1.0em)["] + body + ["]"]
    out.append("#section[Papers]")
    for title, venue, credit, note, link in PAPERS:
        ttl = f"“{t(title)}”"
        ttl = f'#link("{link}")[{ttl}]' if link else ttl
        out.append(f"#block(above: 0.55em, below: 0.3em)[*{ttl} ({t(venue)}) - {t(credit)}:*]")
        if note:
            out.append(f"#block(above: 0.3em)[{t(note)}]")
    out.append("#section[Education]")
    out += [f"- {t(e)}" for e in EDUCATION]
    out.append("#section[Skills]")
    out += [f"- {t(s)}" for s in SKILLS]
    typ = ROOT / "_cv" / "cv.typ"
    typ.write_text("\n".join(out) + "\n")
    (ROOT / "files").mkdir(exist_ok=True)
    # Fonts ship in _cv/fonts (TeX Gyre Termes, a Times clone under the GUST
    # Font License) so the PDF looks the same on any machine.
    subprocess.run(["quarto", "typst", "compile", "--font-path", str(ROOT / "_cv" / "fonts"),
                    str(typ), str(ROOT / "files" / PDF_NAME)], check=True)


if __name__ == "__main__":
    build_qmd()
    build_typst()
    print("wrote cv.qmd and files/" + PDF_NAME)
