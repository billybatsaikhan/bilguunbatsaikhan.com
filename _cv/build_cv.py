"""Build the CV page (cv.qmd) and the downloadable PDF from one source.

Edit the data below, then run from the repo root:

    python3 _cv/build_cv.py

It writes cv.qmd (the website page) and files/Bilguun_Batsaikhan_CV.pdf
(via `quarto typst compile`). Commit both, then `quarto publish gh-pages`.
"""

import html
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent

NAME = "Bilguun (Billy) Batsaikhan"
LOCATION = "Tokyo, Japan"
EMAIL = "bilguunbatsaikhan88@gmail.com"
SITE = "bilguunbatsaikhan.com"
PDF_NAME = "Bilguun_Batsaikhan_CV.pdf"

EXPERIENCE = [
    {
        "org": "Amazon Japan G.K.",
        "place": "Tokyo, Japan",
        "role": "Applied Scientist, Japan Consumer Innovation",
        "dates": "January 2022 – Present",
        "projects": [
            ("Deal demand forecasting for fashion retail", [
                "Researching and building demand forecasting models for deal events (e.g. Prime Day) in Japan’s "
                "fashion category, which buyers use to commit inventory months ahead.",
                "Showed the central forecast under-predicted the largest events by 35–65% one to ten weeks out; "
                "forecasting became the lead focus of a high-priority org goal.",
                "Built a LightGBM + foundation-model (TimesFM, Chronos) ensemble, tuned by an agent loop on a "
                "sealed holdout.",
            ]),
            ("Causal deal recommendations served through AI agents", [
                "Researched and built a causal model (causal forests, EconML) estimating the incremental sales of a "
                "deal for each product segment, so category managers fund deals that grow sales rather than deals "
                "that would have sold anyway.",
                "Showed the incumbent model was effectively a sales ranking (0.997 correlation); shipped the new "
                "ranker for ~590K products to AI assistants through an internal MCP server.",
                "Designed a deal portfolio optimiser (causal lift + integer programming), +11% sales over popularity "
                "ranking offline.",
            ]),
            ("GenAI promotion insights for vendors", [
                "Initiated and built an LLM agent (Strands, Claude Sonnet) that turns promotion data into insights "
                "for vendors in Vendor Central, starting with which campaigns won them new customers.",
                "Designed its LLM-as-judge evaluation and the fix plan behind production, scaled from 18 pilot "
                "vendors to all.",
            ]),
            ("Causal impact estimation for vendor promotion programs", [
                "Researched and built Double ML causal models estimating the 90-day incremental sales of Amazon "
                "vendor programs (e.g. Subscribe & Save coupons and discounts), powering the recommendations vendors "
                "in the US and Japan use to decide which promotions to invest in.",
                "Diagnosed and fixed a SUTVA violation in the production pipeline, making several program effects "
                "significant.",
                "Built the platform’s new feature store, raising vendor coverage +20pp in North America and +16pp "
                "in Japan.",
            ]),
            ("Ultra-fast delivery demand forecasting & selection", [
                "Led science for the launch of an under-2-hour delivery service in Tokyo; researched and built the "
                "selection, catalogue matching and demand forecasting models that decide what each fulfilment "
                "centre stocks.",
                "Designed Japan’s first zip-code-level demand forecast, incl. a quantile model for new items "
                "(52% SMAPE).",
            ]),
            ("Search regionalisation and cost-to-serve reduction", [
                "Researched and designed Japan’s locality signal for search ranking to surface products that ship "
                "from nearby, under a company-wide initiative to cut cost-to-serve; foundation of a launch worth "
                "$44M in annualised search sales.",
                "Showed in A/B tests that only 31.5% of orders shipped from the closest fulfilment centre, informing "
                "fixes.",
                "Defined “fast delivery” for Japan, triggering widgets in 7 more marketplaces ($36.7M in sales over "
                "28 days).",
            ]),
            ("Checkout shipping-option prediction & experimentation", [
                "Researched and built, with a US counterpart scientist, Japan’s first ML model predicting each "
                "customer’s preferred delivery option at checkout, replacing hundreds of static rules.",
                "Delivered $28.5M in operational profit, 193 ms faster checkout and 32K fewer contacts in the A/B "
                "test.",
            ]),
        ],
    },
    {
        "org": "Dentsu Inc.",
        "place": "Tokyo, Japan",
        "role": "Data Scientist, Data Technology Center",
        "dates": "April 2019 – December 2021",
        "projects": [
            ("Monalisa", [
                "Researched and built a scalable model predicting the click-through rate of ad campaigns (LightGBM + "
                "TF Hub embeddings), with a self-serve evaluation tool adopted org-wide.",
            ]),
            ("Trend Search", [
                "Researched and built a breakout-talent detection model on social media & TV signals with business "
                "managers, identifying talent 3–6 months ahead of traditional scouting; doubled early finds and led "
                "to long-term contracts.",
            ]),
            ("X-STACK", [
                "Led R&D for a customer lifetime value solution; validated and built a product recommendation "
                "algorithm from an NTT Research paper on AWS, now offered by Dentsu Digital to e-commerce clients.",
            ]),
        ],
    },
]

PAPERS = [
    ("From Bounds to Probabilities: Distributional Sensitivity Analysis for Omitted Variable Bias in Causal "
     "Machine Learning", "AMLC 2026, Decision Science Workshop", "Co-author",
     "Turns worst-case omitted-variable-bias bounds for Double ML into the probability an effect keeps its sign; "
     "authored the package and the nonlinear proof.", None),
    ("Accelerated Double Machine Learning", "Amazon internal conference, 2025", "Co-author",
     "GPU + Ray Double ML, 50x faster than production models and 2x faster than EconML; presented the AMLC 2025 "
     "tutorial with NVIDIA.", None),
    ("Contextual Targeting for Defaulting: Defaulting Scheduled Delivery for Japan Marketplace",
     "Amazon internal conference, 2025", "Author", None, None),
    ("Predicting Talent Breakout Rate using Twitter and TV data", "JSAI, 2021", "Author", None,
     "https://arxiv.org/abs/2511.16905"),
]

EDUCATION = [
    ("American University in Bulgaria", "Blagoevgrad, Bulgaria", "B.S. in Computer Science", "2016 – 2018"),
    ("Santa Monica College", "Santa Monica, California", "Transferred into the third year of the B.S.",
     "2014 – 2016"),
]

SKILLS = [
    "Python, Spark-based large-scale data analysis, causal inference (DoubleML, EconML, causal forests), "
    "forecasting (LightGBM, XGBoost, TimesFM, Chronos), deep learning libraries.",
    "LLM agents and evaluation: Claude Code, MCP servers, Strands Agents, LLM-as-judge and golden test sets.",
    "Experience using AWS (SageMaker, EMR, Step Functions) and GCP solutions.",
    "Languages: Mongolian (native), English (fluent), Japanese (JLPT N2; presents technical work in Japanese).",
]


# ---------------------------------------------------------------- HTML page
def h(text):
    return html.escape(text, quote=False)


def entry_html(org, place, role, dates):
    return (f'<div class="cv-entry"><div class="cv-row"><span class="cv-org">{h(org)}</span>'
            f'<span class="cv-place">{h(place)}</span></div>'
            f'<div class="cv-row"><span class="cv-role">{h(role)}</span>'
            f'<span class="cv-dates">{h(dates)}</span></div></div>')


def build_qmd():
    out = [
        "---",
        'title: "CV"',
        # Share-preview text only, so it doesn't show as a subtitle on the page.
        "open-graph:",
        '  description: "CV of Bilguun (Billy) Batsaikhan, Applied Scientist at Amazon Japan: causal inference, '
        'forecasting and LLM agents in production."',
        "twitter-card:",
        '  description: "CV of Bilguun (Billy) Batsaikhan, Applied Scientist at Amazon Japan: causal inference, '
        'forecasting and LLM agents in production."',
        "toc: false",
        "page-layout: article",
        "---",
        "",
        "<!-- Generated by _cv/build_cv.py. Edit that file, not this one. -->",
        "",
        '```{=html}',
        '<div class="cv">',
        f'<div class="cv-head"><div class="cv-contact">{h(LOCATION)} · '
        f'<a href="mailto:{EMAIL}">{EMAIL}</a></div>'
        f'<a class="btn btn-outline-primary btn-sm cv-download" href="files/{PDF_NAME}" download>'
        f'<i class="bi bi-file-earmark-pdf"></i> Download PDF</a></div>',
        '<h2 class="cv-section">Professional experience</h2>',
    ]
    for job in EXPERIENCE:
        out.append(entry_html(job["org"], job["place"], job["role"], job["dates"]))
        out.append('<div class="cv-projects">')
        for title, bullets in job["projects"]:
            out.append(f'<h3 class="cv-project">{h(title)}</h3><ul>')
            out += [f"<li>{h(b)}</li>" for b in bullets]
            out.append("</ul>")
        out.append("</div>")
    out.append('<h2 class="cv-section">Papers</h2><ul class="cv-papers">')
    for title, venue, credit, note, link in PAPERS:
        t = f'<a href="{link}">“{h(title)}”</a>' if link else f"“{h(title)}”"
        line = f'<li><span class="cv-paper-title">{t}</span> <span class="cv-muted">({h(venue)}) · {h(credit)}</span>'
        if note:
            line += f'<div class="cv-paper-note">{h(note)}</div>'
        out.append(line + "</li>")
    out.append("</ul>")
    out.append('<h2 class="cv-section">Education</h2>')
    for school in EDUCATION:
        out.append(entry_html(*school))
    out.append('<h2 class="cv-section">Skills</h2><ul>')
    out += [f"<li>{h(s)}</li>" for s in SKILLS]
    out += ["</ul>", "</div>", "```", ""]
    (ROOT / "cv.qmd").write_text("\n".join(out))


# ---------------------------------------------------------------- Typst PDF
def t(text):
    text = re.sub(r'([\\#$*_@<>\[\]`~])', r"\\\1", text)
    return text


def build_typst():
    out = [
        '#set document(title: "' + NAME + ' CV", author: "' + NAME + '")',
        '#set page(paper: "a4", margin: (x: 1.6cm, y: 1.4cm))',
        '#set text(font: "Inter", size: 9.5pt, '
        'fill: rgb("#1a1a1a"))',
        "#set par(leading: 0.5em, justify: false)",
        '#show link: set text(fill: rgb("#2a6496"))',
        "#set list(indent: 0.6em, body-indent: 0.5em, spacing: 0.45em, marker: text(fill: rgb(\"#1a1a1a\"))[•])",
        "#let section(name) = { v(0.9em); text(size: 10.5pt, weight: \"bold\", tracking: 0.06em, "
        "fill: rgb(\"#2a6496\"), upper(name)); v(-0.55em); line(length: 100%, stroke: 0.5pt + rgb(\"#2a6496\")); "
        "v(0.25em) }",
        "#let entry(org, place, role, dates) = { grid(columns: (1fr, auto), align: (left, right), row-gutter: 0.45em, "
        "text(weight: \"bold\", org), place, emph(role), text(fill: rgb(\"#555555\"), dates)); v(0.2em) }",
        "#let project(name) = { v(0.45em); text(weight: \"bold\", name); v(-0.2em) }",
        "",
        "#align(center)[",
        f'  #text(size: 18pt, weight: "bold")[{t(NAME)}] \\',
        f'  #v(0.1em) {t(LOCATION)} #h(0.5em)·#h(0.5em) #link("mailto:{EMAIL}")[{t(EMAIL)}] '
        f'#h(0.5em)·#h(0.5em) #link("https://{SITE}")[{t(SITE)}]',
        "]",
        "#section[Professional experience]",
    ]
    for i, job in enumerate(EXPERIENCE):
        if i:
            out.append("#v(0.6em)")
        for k, (title, bullets) in enumerate(job["projects"]):
            body = [f"#project[{t(title)}]"] + [f"- {t(b)}" for b in bullets]
            if k == 0:
                out.append("#block(breakable: false)[")
                out.append(f'#entry[{t(job["org"])}][{t(job["place"])}][{t(job["role"])}][{t(job["dates"])}]')
                out.append("#pad(left: 1.1em)[")
                out += body
                out += ["]", "]"]
            else:
                out.append("#pad(left: 1.1em)[")
                out += body
                out.append("]")
    out.append("#section[Papers]")
    for title, venue, credit, note, link in PAPERS:
        ttl = f"*“{t(title)}”*"
        if link:
            ttl = f'#link("{link}")[{ttl}]'
        line = f"- {ttl} ({t(venue)}) · {t(credit)}"
        if note:
            line += f" \\ {t(note)}"
        out.append(line)
    out.append("#section[Education]")
    for school in EDUCATION:
        out.append("#entry[" + "][".join(t(x) for x in school) + "]")
    out.append("#section[Skills]")
    out += [f"- {t(s)}" for s in SKILLS]
    typ = ROOT / "_cv" / "cv.typ"
    typ.write_text("\n".join(out) + "\n")
    (ROOT / "files").mkdir(exist_ok=True)
    # Fonts ship in _cv/fonts (Inter, SIL Open Font License) so the PDF looks the same on any machine.
    subprocess.run(["quarto", "typst", "compile", "--font-path", str(ROOT / "_cv" / "fonts"),
                    str(typ), str(ROOT / "files" / PDF_NAME)], check=True)


if __name__ == "__main__":
    build_qmd()
    build_typst()
    print("wrote cv.qmd and files/" + PDF_NAME)
