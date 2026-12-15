"""Build the CV page (cv.qmd) and the downloadable PDF from one source.

Edit the data below, then run from the repo root:

    python3 _cv/build_cv.py

It writes cv.qmd (the website page) and files/Bilguun_Batsaikhan_CV.pdf
(via `quarto typst compile`). Commit both, then `quarto publish gh-pages`.

The text is Billy's handwritten 2025 CV kept as is, with newer projects,
papers and GenAI work added in the same prose and structure: a bold project
name with a one-line overview, then dash bullets, with "Impact:" inside the
last bullet.
"""

import html
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent

NAME = "Billy Batsaikhan (Applied Scientist @Amazon JP)"
EMAIL = "bilguunbatsaikhan88@gmail.com"
SITE = "https://www.bilguunbatsaikhan.com"
PHONE = "+81 70 8523 8525"
PHONE_TEL = "+817085238525"
PDF_NAME = "Bilguun_Batsaikhan_CV.pdf"

# Each project: (name, overview, [bullets]).
EXPERIENCE = [
    {
        "org": "Amazon Japan G.K.",
        "place": "Tokyo, Japan",
        "role": "Applied Scientist, Japan Consumer Innovation",
        "dates": "January 2022 – Present",
        "projects": [
            # ---- added in 2026 ----
            ("Deal Demand Forecasting (Current)",
             "Owning demand forecasting for deal events (e.g. Prime Day) in JP fashion, where buyers commit "
             "inventory months before each event.",
             [
                 "Graded the existing central and promotion forecasts on 12 months of deal events at the lead times "
                 "when buyers place orders, and showed the central forecast under-predicted the largest events by "
                 "35–65% one to ten weeks out. Traced idle stock back to manual commit buys that use the vendor’s "
                 "suggested amount and no forecast.",
                 "Built a blend of LightGBM, time-series foundation models (TimesFM, Chronos) and the central "
                 "forecast, and an autonomous research loop on Claude Code that tests one forecasting change per run "
                 "on SageMaker against a sealed holdout under a fixed compute budget.",
                 "Impact: Demand forecasting became the first modelling focus of a high-priority org goal for deal "
                 "events. Gave buyers the new deal forecasts side by side with the existing forecasts for ~730K products ahead "
                 "of a major sale event.",
             ]),
            ("Causal Deal Recommendations",
             "Researched and built a causal model that estimates the incremental sales of a deal per product "
             "segment, so category managers fund deals that grow sales rather than deals that would have sold "
             "anyway.",
             [
                 "Showed the existing model was effectively a sales ranking (rank correlation of 0.997 with sales), "
                 "so funding went to products that sell well even without a deal. Built the new ranker on EconML’s "
                 "causal forests to correct for how managers pick deals, bringing the rank correlation with sales "
                 "down to 0.22.",
                 "Designed a deal portfolio optimiser that combines incremental-lift scores with integer linear "
                 "programming under budget, slot and margin constraints, capturing ~11% more sales than "
                 "popularity-based selection offline.",
                 "Impact: Shipped the ranker for ~590K products to category managers’ AI assistants through an "
                 "internal MCP server, and presented the ranker to business teams in Japanese.",
             ]),
            ("GenAI Promotion Insights",
             "Initiated and built an LLM agent (Strands, Claude Sonnet) that turns promotion data into insights for "
             "vendors in Vendor Central, starting with whether each campaign brought new customers.",
             [
                 "Designed the evaluation with a golden test set, rule-based checks and LLM-as-judge rubrics, and "
                 "built a no-code app where PMs edit prompt sections and compare variants. Wrote the fix plan that "
                 "makes every insight number match Vendor Central’s own numbers.",
                 "Impact: The production pipeline is built on the plan and scaled from 18 pilot vendors to every "
                 "assigned vendor; engineering now owns the production jobs.",
             ]),
            ("GenAI & Agentic Workflows",
             "Made AI coding agents part of the team’s science and served models to AI agents.",
             [
                 "Created a shared skills package that works across Claude Code, Kiro and Cline, where colleagues "
                 "now make most of the contributions. The org featured the skills package in the org all-hands. Gave a "
                 "talk on Claude Code for data science to the core science team and wrote about the Claude Code data "
                 "science workflow on bilguunbatsaikhan.com.",
                 "Served models to AI assistants as MCP tools (deal rankings, vendor metric attribution validated "
                 "against production for 7 vendors), and built an MCP elicitation template that collects user "
                 "feedback inside the chat, proposed as a standard for the org’s MCP servers.",
             ]),
            # ---- from the 2025 CV, as written (tense updated now that it is past) ----
            ("Potential Sales Impact estimation",
             "Architected and led development of a causal inference system leveraging Double Machine Learning to "
             "automate estimation of promotional impact.",
             [
                 "Coordinated PMs, scientists, and engineers to build a hands-off-the-wheel causal impact estimation "
                 "system. Led the design and mentored scientists and engineers on MLOps best practices via design doc "
                 "reviews. Worked on a scalable automated evaluation of impact estimates across marketplaces.",
                 # added
                 "Impact: Found and fixed a bias in how the pipeline built treatment and control groups (a SUTVA "
                 "violation), a fix that moved multiple programs from no significant effect to a significant effect. Built "
                 "the new feature store, raising vendor coverage by ~20pp in NA and ~16pp in JP, and onboarded 2 "
                 "Subscribe & Save programs, now live in the US & JP.",
             ]),
            # ---- added: 2024–2025 project missing from the 2025 CV ----
            ("Ultra-Fast Delivery",
             "Led science for the launch of a new under-2-hour delivery service for everyday essentials in Tokyo. "
             "Researched and built the selection algorithm that decides which products the new fulfilment centres "
             "stock, the core output that every dependent system and team (supply chain, last-mile delivery, "
             "category and fulfilment) built on.",
             [
                 "Built the selection algorithm end to end, from candidate products to the final selection table, "
                 "with storage and hazmat rules and a ranking by demand velocity and projected profitability. "
                 "Analysed 500K+ offline products and 360K+ SKUs for pack-size optimisation with a GenAI "
                 "extraction flow co-designed with the team’s principal scientist.",
                 "To feed the selection, matched offline retail data to Amazon products with JAN codes, pack-size "
                 "checks and a price guardrail (72% accuracy at 44% coverage), and built JP’s first zip-code-level "
                 "demand forecast by redistributing regional forecasts, with an XGBoost quantile model for the 11% "
                 "of products with no sales history (52% SMAPE).",
                 "Impact: Ultra-Fast Delivery launched in January 2025 stocking the products the selection algorithm chose. Caught over-forecasting in the "
                 "pilot zip codes and shipped a demand recalibration.",
             ]),
            # ---- from the 2025 CV, as written ----
            ("Smart Defaulting",
             "Led the design and end-to-end deployment of Amazon’s first ML-based checkout delivery defaulting "
             "system, replacing legacy rule-based logic.",
             [
                 "Coordinated scientists and engineers across marketplaces to move the business rule-based default "
                 "delivery method setting approach into ML-model-based defaulting. Used XGBoost + real-time "
                 "inference hosted on SageMaker; implemented CI/CD, feature drift monitoring, and retraining "
                 "strategy. Continuously served as a bridge among scientists, engineers, and PMs to improve "
                 "communication between stakeholders.",
                 "Impact: Led to -0.15% reduction in total time to checkout, 41% improvement in opt-out rate "
                 "compared to the previous opt-out rate. As a side effect, increased revenue by $28MM and profits by "
                 "$9.2MM. All results were statistically significant. Post-successful launch, defined a 3-year "
                 "vision for global ML checkout defaulting and handed off the project to a junior scientist; worked "
                 "with stakeholders to secure the headcount budget.",
             ]),
            ("Regionalization",
             "Improved JP fulfillment efficiency by integrating geospatial features into the search ranker.",
             [
                 "Collaborated with scientists and engineers across marketplaces to implement a “locality/distance” "
                 "signal in the Search ranking algorithm. Worked with topology and network experts to design what "
                 "should be considered as close/far in JP. Owned stakeholder management, experiment design, model "
                 "training, and integration to production.",
                 "Impact: The regionalization ranker is the current production algorithm serving all JP customers. "
                 "The A/B test showed a statistically significant increase in shipped units from closeby FCs (finance "
                 "estimated the reduction in ship distance to reduce ship costs by $4MM/year). Collaborated with EU "
                 "marketplace scientists to help the EU scientists build an EU version of the regionalization model "
                 "based on JP marketplace learnings. Handed off the regionalization project to a new team member and "
                 "mentored the new member for over a year, leading the new member to design additional experiments "
                 "in a different domain.",
                 # added
                 "Defined “fast” delivery for JP as 1-day or better; the 1-day definition became the trigger of fast-delivery "
                 "widgets on product pages, later expanded to AU, MX and EU5 ($36.7MM rolled-up sales over 28 "
                 "days).",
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
             "Monalisa is a solution for predicting the Click-Through-Rate (CTR) of ad campaigns.",
             [
                 "Built scalable CTR prediction system using LightGBM + TF Hub embeddings; implemented self-serve "
                 "model evaluation tool, now adopted org-wide.",
             ]),
            ("Trend Search",
             "Identified breakout talents 3–6 months ahead of traditional scouting using hybrid social media & TV "
             "signal detection.",
             [
                 "Managed business managers and iteratively built the trend detection algorithm and a simple UI. Trend "
                 "Search identified 2x more early talents and led to long-term promotional activity contracts.",
             ]),
            ("X-STACK project",
             "X-STACK is a digital advertising solution focused on predicting Customer Lifetime Value (LTV).",
             [
                 "Led the R&D to explore possible improvements to the project. Validated the benefits of a product "
                 "recommendation algorithm (paper by NTT Research). Implemented the research paper’s product "
                 "recommendation algorithm in Python. Designed and deployed an end-to-end pipeline on AWS.",
                 "Impact: The algorithm became one of the predictive solutions offered by Dentsu Digital to "
                 "e-commerce clients.",
             ]),
        ],
    },
]

# (title, venue, credit, paragraph, link or None)
PAPERS = [
    # added
    ("From Bounds to Probabilities: Distributional Sensitivity Analysis for Omitted Variable Bias in Causal "
     "Machine Learning", "AMLC 2026, Decision Science Workshop", "Author",
     "Extended the 2025 probabilistic omitted variable bias work into a paper accepted as a workshop poster. The "
     "method turns the worst-case bias bound for Double ML into one score per program, the share of simulated "
     "missing covariates that keep the estimate positive, so a scientist reads 6 scores instead of 612 rows. "
     "Authored the Python package, drafted the proof for nonlinear confounding, and ran ~3,000 "
     "simulations plus validations on vendor programs.", None),
    # from the 2025 CV, as written
    ("Using Sensitivity Analysis to Probabilistically Analyze Omitted Variable Biases",
     "Amazon internal conference, 2025", "Co-author",
     "Collaborated with scientists across marketplaces to implement an algorithm for characterizing potential "
     "omitted variables bias in estimating average treatment effects using OLS or Double/Debiased Machine Learning. "
     "Owned and developed a three-part estimation approach: assigning probabilistic distributions to parameters, "
     "exploring different regression strategies, and estimating OVB distribution through Monte Carlo sampling. "
     "Conducted extensive numerical experiments and collected results demonstrating the methodology’s "
     "effectiveness using 17 Average Treatment Effects from an Amazon setting, successfully quantifying bias risk "
     "for decision-makers.", None),
    ("Accelerated Double Machine Learning", "Amazon internal conference, 2025", "Co-author",
     "Collaborated with scientists across marketplaces to design and implement a high-performance Python-based "
     "solution for Double/Debiased Machine Learning, achieving 50x speedup over existing production models and 2x "
     "faster processing than Microsoft’s EconML library. Developed GPU-accelerated implementation utilizing Ray for "
     "parallel computing, with novel optimization for multi-treatment scenarios. Built and executed comprehensive "
     "benchmarking across 76 diverse datasets (sellers, vendors, consumers), successfully reducing processing time "
     "to under one minute for mid-sized datasets. Results demonstrated significant performance gains in both single "
     "and multiple-treatment scenarios.", None),
    ("Contextual Targeting for Defaulting: Defaulting Scheduled Delivery for Japan Marketplace",
     "Amazon internal conference, 2025", "Author",
     "Collaborated with a counterpart scientist in the US to build the first ML-driven Checkout defaulting "
     "system. Around 15% of JP Prime customers selected a ship option different from the default ship "
     "option. Introduced Contextual Targeting for Defaulting to improve the Checkout experience for Amazon "
     "customers by transforming the current rule-based defaulting logic to an ML-based policy better aligned with "
     "customers’ preferences. Experiment results confirmed the significant improvement of ML-based approaches over "
     "the legacy rule-based DO defaulting method.", None),
    ("Predicting Talent Breakout Rate using Twitter and TV data", "JSAI, 2021", "Author",
     "Collaborated with Dentsu campaign managers to explore and compare different time series forecasting "
     "methodologies to predict rising talents based on Twitter and TV data. Analyzed and summarized the pros and "
     "cons of different methods. The paper can be found here:",
     "https://doi.org/10.11517/pjsai.JSAI2020.0_1K3ES202"),
]

# (title, result, bullets)
COMPETITIONS = [
    ("ARC Prize 2026, ARC-AGI-3 (Kaggle)", "Silver medal, rank 67 of 4,926 teams (top 1.4%)", [
        "Adapted a public LLM agent that learns 110 unseen, rule-less grid games by playing, offline on 1 GPU in 9 hours.",
        "Each turn a 4-bit Qwen model sees an upscaled board image and a text diff, then writes Python in a "
        "persistent sandbox to infer the rules and send move batches (breadth-first search once rules are known); "
        "110 games share 10 SGLang streams under a score-aware scheduler that shifts GPU time from stuck games to "
        "games that still score.",
    ]),
]

EDUCATION = [
    "Bachelor of Computer Science from American University, Blagoevgrad, Bulgaria",
    "Santa Monica College, California, United States (transferred to American University)",
]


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
        f'<div class="cv-head"><div><div class="cv-name">{h(NAME)}</div>'
        f'<div class="cv-contact"><strong>Email</strong>: <a href="mailto:{EMAIL}">{EMAIL}</a> &nbsp; <strong>Phone</strong>: <a href="tel:{PHONE_TEL}">{PHONE}</a></div></div>'
        f'<a class="btn btn-outline-primary btn-sm cv-download" href="files/{PDF_NAME}" download>'
        f'<i class="bi bi-file-earmark-pdf"></i> Download PDF</a></div>',
        '<h2 class="cv-section">Professional experience</h2>',
    ]
    for job in EXPERIENCE:
        out.append(
            f'<div class="cv-entry"><div><span class="cv-org">{h(job["org"])}</span> {h(job["place"])}</div>'
            f'<div class="cv-row"><span class="cv-role">{h(job["role"])}</span>'
            f'<span class="cv-role">{h(job["dates"])}</span></div></div>')
        for name, overview, bullets in job["projects"]:
            out.append(f'<p class="cv-project"><strong>{h(name)}:</strong> {h(overview)}</p><ul class="cv-dash">')
            out += [f"<li>{h(b)}</li>" for b in bullets]
            out.append("</ul>")
    out.append('<h2 class="cv-section">Papers</h2>')
    for title, venue, credit, para, link in PAPERS:
        out.append(f'<p class="cv-paper-title"><strong>“{h(title)}” ({h(venue)}) - {h(credit)}:</strong></p>')
        tail = f' <a href="{link}">{h(link)}</a>.' if link else ""
        out.append(f'<p class="cv-paper-note">{h(para)}{tail}</p>')
    out.append('<h2 class="cv-section">Competitions</h2>')
    for name, result, bullets in COMPETITIONS:
        out.append(f'<p class="cv-project"><strong>{h(name)}:</strong> {h(result)}</p><ul class="cv-dash">')
        out += [f"<li>{h(b)}</li>" for b in bullets]
        out.append("</ul>")
    out.append('<h2 class="cv-section">Education</h2><ul class="cv-dash">')
    out += [f"<li>{h(e)}</li>" for e in EDUCATION]
    out += ["</ul>", "</div>", "```", ""]
    (ROOT / "cv.qmd").write_text("\n".join(out))


# ---------------------------------------------------------------- Typst PDF
def t(text):
    return re.sub(r'([\\#$*_@<>\[\]`~])', r"\\\1", text)


# Mirrors the Google Docs original: Times 11pt, US Letter, narrow margins,
# bold underlined section headings, dash bullets with a hanging indent.
PREAMBLE = r'''#set document(title: "Billy Batsaikhan CV", author: "Bilguun Batsaikhan")
#set page(paper: "us-letter", margin: (x: 0.6in, y: 0.55in))
#set text(font: "TeX Gyre Termes", size: 11pt)
#set par(leading: 0.56em, justify: false, spacing: 0.55em)
#show link: set text(fill: rgb("#1155cc"))
#show link: underline
#set list(indent: 0.12in, body-indent: 0.12in, spacing: 0.62em, marker: text(fill: black)[•])
#let section(name) = { v(1.3em); text(weight: "bold", underline(upper(name))); v(0.6em) }
#let entry(org, place, role, dates) = {
  block(spacing: 0.4em, [#text(weight: "bold", org) #place])
  block(above: 0.45em, below: 0.3em, grid(columns: (1fr, auto), emph(role), emph(dates)))
}
#let project(name, overview) = block(above: 1.1em, below: 0.55em, [#text(weight: "bold", name + ":") #overview])
'''


def build_typst():
    out = [
        PREAMBLE,
        f'#text(size: 14pt, weight: "bold")[{t(NAME)}] \\',
        f'*Email*: #link("mailto:{EMAIL}")[{t(EMAIL)}] *Phone*: #link("tel:{PHONE_TEL}")[{t(PHONE)}] *Writing*: #link("{SITE}")[{t(SITE)}]',
        "#section[Professional experience]",
    ]
    for i, job in enumerate(EXPERIENCE):
        if i:
            out.append("#v(1.2em)")
        head = f'#entry[{t(job["org"])}][{t(job["place"])}][{t(job["role"])}][{t(job["dates"])}]'
        for k, (name, overview, bullets) in enumerate(job["projects"]):
            body = [f"#project[{t(name)}][{t(overview)}]"] + [f"- {t(b)}" for b in bullets]
            if k == 0:  # keep the company line with its first project
                out += ["#block(breakable: false)[", head] + body + ["]"]
            else:  # keep each project on one page
                out += ["#block(breakable: false, above: 1.1em)["] + body + ["]"]
    for i, (title, venue, credit, para, link) in enumerate(PAPERS):
        tail = f' #link("{link}")[{t(link)}].' if link else ""
        paper = [f"#block(above: 1.05em, below: 0.45em)[*“{t(title)}” ({t(venue)}) - {t(credit)}:*]",
                 f"#block(above: 0.4em)[{t(para)}{tail}]"]
        # keep each paper whole, and the PAPERS heading with the first one
        out += ["#block(breakable: false" + (")[" if i == 0 else ", above: 1.6em)[")] \
            + (["#section[Papers]"] if i == 0 else []) + paper + ["]"]
    for i, (name, result, bullets) in enumerate(COMPETITIONS):
        out += ["#block(breakable: false)["] + (["#section[Competitions]"] if i == 0 else []) \
            + [f"#project[{t(name)}][{t(result)}]"] + [f"- {t(b)}" for b in bullets] + ["]"]
    out += ["#block(breakable: false)[", "#section[Education]"] + [f"- {t(e)}" for e in EDUCATION] + ["]"]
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
