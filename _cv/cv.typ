#set document(title: "Billy Batsaikhan CV", author: "Bilguun Batsaikhan")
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

#text(size: 16pt, weight: "bold")[Billy Batsaikhan (Applied Scientist \@Amazon JP)] \
*Email*: #link("mailto:bilguunbatsaikhan88@gmail.com")[bilguunbatsaikhan88\@gmail.com] *Writing*: #link("https://www.bilguunbatsaikhan.com")[https://www.bilguunbatsaikhan.com]
#section[Professional experience]
#block(breakable: false)[
#entry[Amazon Japan G.K.][Tokyo, Japan][Applied Scientist, Japan Consumer Innovation][January 2022 – Present]
#project[Deal demand forecasting][Owning demand forecasting for deal events (e.g. Prime Day) in Japan’s fashion category, which buyers use to commit inventory months ahead.]
#pad(left: 1.1em)[
- Showed the central forecast under-predicted the largest events by 35–65% one to ten weeks out, and traced idle stock to manual commit buys that use no forecast at all.
- Built a LightGBM + foundation-model (TimesFM, Chronos) ensemble, tuned by an autonomous agent loop against a sealed holdout under a fixed compute budget.
- *Impact:* demand forecasting became the lead modelling focus of a high-priority org goal; gave buyers my forecasts beside the existing ones for \~730K products ahead of a major sale event.
]
]
#block(breakable: false, above: 1.0em)[
#project[Causal deal recommendations served through AI agents][Researched and built a causal model (causal forests, EconML) estimating the incremental sales of a deal for each product segment, so category managers fund deals that grow sales rather than deals that would have sold anyway.]
#pad(left: 1.1em)[
- Showed the incumbent model was effectively a sales ranking (0.997 rank correlation with sales, against 0.22 for the new model) and corrected for how managers pick deals.
- Designed a deal portfolio optimiser (causal lift + integer programming under budget and margin), capturing \~11% more sales than popularity ranking offline.
- *Impact:* shipped to category managers’ AI assistants through an internal MCP server for \~590K products; presented it to business teams in Japanese.
]
]
#block(breakable: false, above: 1.0em)[
#project[GenAI promotion insights for vendors][Initiated and built an LLM agent (Strands, Claude Sonnet) that turns promotion data into insights for vendors in Vendor Central, starting with which campaigns won them new customers.]
#pad(left: 1.1em)[
- Designed its evaluation (golden test set, LLM-as-judge rubrics, a no-code prompt testing app) and the fix plan that makes every insight match Vendor Central’s own numbers.
- *Impact:* the production pipeline runs on that plan, scaled from 18 pilot vendors to every assigned vendor, and is now owned by engineering.
]
]
#block(breakable: false, above: 1.0em)[
#project[Causal impact estimation for vendor promotion programs][Researched and built Double ML causal models estimating the 90-day incremental sales of Amazon vendor programs (e.g. Subscribe & Save coupons and discounts), powering the recommendations vendors in the US and Japan use to decide which promotions to invest in.]
#pad(left: 1.1em)[
- Diagnosed and fixed a SUTVA violation in the production pipeline, turning several null program effects significant; built the new feature store (+20pp vendor coverage in NA, +16pp in Japan).
- Coordinated PMs, scientists and engineers across the US and Japan; secured headcount for 2 applied scientists and 2 software engineers by sizing how many more programs faster onboarding unlocks.
- *Impact:* launched 2 Subscribe & Save programs in the US and Japan, the first with recommendations at the discount level.
]
]
#block(breakable: false, above: 1.0em)[
#project[Ultra-fast delivery demand forecasting & selection][Led science for the launch of an under-2-hour delivery service in Tokyo, owning the selection, catalogue matching and demand forecasting that decide what each new fulfilment centre stocks.]
#pad(left: 1.1em)[
- Designed Japan’s first zip-code-level demand forecast by redistributing regional forecasts, plus an XGBoost quantile model for new items with no sales history (52% SMAPE).
- Built offline-to-online product matching (JAN codes, pack-size checks, price guardrail) at 72% accuracy, and automated selection with storage, hazmat and profitability rules.
- *Impact:* launched in January 2025; caught over-forecasting in pilot zip codes and shipped a demand recalibration.
]
]
#block(breakable: false, above: 1.0em)[
#project[Search regionalisation & fast-delivery discovery][Designed Japan’s locality signal for search ranking to steer customers towards inventory fulfilled close to them, under a company-wide initiative to cut cost-to-serve.]
#pad(left: 1.1em)[
- Defined Japan-specific distance tiers from shipping data and fulfilment-centre locations; owned experiment design, model training and integration to production across 2 A/B tests.
- Showed only 31.5% of orders shipped from the closest fulfilment centre and that fast is not close in Japan, which fed fulfilment-system changes.
- *Impact:* the locality-aware ranker now serves all JP customers (\$44M annualised search sales); my definition of fast delivery triggered widgets in AU, MX & EU5 (\$36.7M in sales over 28 days).
]
]
#block(breakable: false, above: 1.0em)[
#project[Smart Defaulting][Led the design and end-to-end deployment of Japan’s first ML checkout delivery-defaulting system with a US scientist, replacing hundreds of static rules.]
#pad(left: 1.1em)[
- Built an XGBoost model with real-time inference on SageMaker, CI/CD, feature-drift monitoring and a retraining policy; set the launch threshold by simulation within capacity limits.
- *Impact:* \$28.5M operational profit, 193 ms faster checkout and 32K fewer customer contacts in the A/B test; defined a 3-year vision for global ML checkout defaulting.
]
]
#block(breakable: false, above: 1.0em)[
#project[Science leadership][Raised the science and engineering bar across Japan Consumer Innovation.]
#pad(left: 1.1em)[
- Co-authored the org-wide launch criteria (owned the design doc & review criterion) and taught JP retail’s first experimentation workshop.
- Created the team’s shared AI coding-agent skills, now mostly built by colleagues and featured at the org all-hands; wrote an ML system design interview kit and mentored new scientists.
]
]
#v(0.5em)
#block(breakable: false)[
#entry[Dentsu Inc.][Tokyo, Japan][Data Scientist, Data Technology Center][April 2019 – December 2021]
#project[Monalisa][A solution for predicting the click-through rate (CTR) of ad campaigns.]
#pad(left: 1.1em)[
- Built a scalable CTR prediction system (LightGBM + TF Hub embeddings) and a self-serve model evaluation tool, now adopted org-wide.
]
]
#block(breakable: false, above: 1.0em)[
#project[Trend Search][Identified breakout talent 3–6 months ahead of traditional scouting using hybrid social media & TV signal detection.]
#pad(left: 1.1em)[
- Managed business managers and iteratively built the detection model and a simple UI; doubled early finds and signed long-term promotional contracts.
]
]
#block(breakable: false, above: 1.0em)[
#project[X-STACK][A digital advertising solution predicting customer lifetime value (LTV).]
#pad(left: 1.1em)[
- Led the R&D: validated and built a product recommendation algorithm from an NTT Research paper, with an end-to-end pipeline on AWS.
- *Impact:* became one of Dentsu Digital’s predictive solutions for e-commerce clients.
]
]
#section[Papers]
#block(above: 0.55em, below: 0.3em)[*“From Bounds to Probabilities: Distributional Sensitivity Analysis for Omitted Variable Bias in Causal Machine Learning” (AMLC 2026, Decision Science Workshop) - Co-author:*]
#block(above: 0.3em)[Turns worst-case omitted-variable-bias bounds for Double ML into the probability an effect keeps its sign; authored the package and the nonlinear proof.]
#block(above: 0.55em, below: 0.3em)[*“Accelerated Double Machine Learning” (AMLC 2025) - Co-author:*]
#block(above: 0.3em)[GPU + Ray Double ML, 50x faster than production models and 2x faster than EconML; presented the AMLC 2025 tutorial with NVIDIA’s RAPIDS team.]
#block(above: 0.55em, below: 0.3em)[*“Contextual Targeting for Defaulting: Defaulting Scheduled Delivery for Japan Marketplace” (Amazon internal conference, 2025) - Author:*]
#block(above: 0.55em, below: 0.3em)[*#link("https://doi.org/10.11517/pjsai.JSAI2020.0_1K3ES202")[“Predicting Talent Breakout Rate using Twitter and TV data”] (JSAI, 2021) - Author:*]
#section[Education]
- Bachelor of Computer Science, American University in Bulgaria, Blagoevgrad, Bulgaria
- Santa Monica College, California, United States (transferred to American University in Bulgaria)
#section[Skills]
- Python, Spark-based large-scale data analysis, causal inference (DoubleML, EconML, causal forests), forecasting (LightGBM, XGBoost, TimesFM, Chronos), deep learning libraries.
- LLM agents and evaluation: Claude Code, MCP servers, Strands Agents, LLM-as-judge and golden test sets; AWS (SageMaker, EMR, Step Functions) and GCP.
- Languages: Mongolian (native), English (fluent), Japanese (JLPT N2; presents technical work in Japanese).
