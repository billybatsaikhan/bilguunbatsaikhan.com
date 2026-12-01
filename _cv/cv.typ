#set document(title: "Bilguun (Billy) Batsaikhan CV", author: "Bilguun (Billy) Batsaikhan")
#set page(paper: "a4", margin: (x: 1.6cm, y: 1.4cm))
#set text(font: "Inter", size: 9.5pt, fill: rgb("#1a1a1a"))
#set par(leading: 0.5em, justify: false)
#show link: set text(fill: rgb("#2a6496"))
#set list(indent: 0.6em, body-indent: 0.5em, spacing: 0.45em, marker: text(fill: rgb("#1a1a1a"))[•])
#let section(name) = { v(0.9em); text(size: 10.5pt, weight: "bold", tracking: 0.06em, fill: rgb("#2a6496"), upper(name)); v(-0.55em); line(length: 100%, stroke: 0.5pt + rgb("#2a6496")); v(0.25em) }
#let entry(org, place, role, dates) = { grid(columns: (1fr, auto), align: (left, right), row-gutter: 0.45em, text(weight: "bold", org), place, emph(role), text(fill: rgb("#555555"), dates)); v(0.2em) }
#let project(name) = { v(0.45em); text(weight: "bold", name); v(-0.2em) }

#align(center)[
  #text(size: 18pt, weight: "bold")[Bilguun (Billy) Batsaikhan] \
  #v(0.1em) Tokyo, Japan #h(0.5em)·#h(0.5em) #link("mailto:bilguunbatsaikhan88@gmail.com")[bilguunbatsaikhan88\@gmail.com] #h(0.5em)·#h(0.5em) #link("https://bilguunbatsaikhan.com")[bilguunbatsaikhan.com]
]
#section[Professional experience]
#block(breakable: false)[
#entry[Amazon Japan G.K.][Tokyo, Japan][Applied Scientist, Japan Consumer Innovation][January 2022 – Present]
#pad(left: 1.1em)[
#project[Deal demand forecasting for fashion retail]
- Researching and building demand forecasting models for deal events (e.g. Prime Day) in Japan’s fashion category, which buyers use to commit inventory months ahead.
- Showed the central forecast under-predicted the largest events by 35–65% one to ten weeks out; forecasting became the lead focus of a high-priority org goal.
- Built a LightGBM + foundation-model (TimesFM, Chronos) ensemble, tuned by an agent loop on a sealed holdout.
]
]
#pad(left: 1.1em)[
#project[Causal deal recommendations served through AI agents]
- Researched and built a causal model (causal forests, EconML) estimating the incremental sales of a deal for each product segment, so category managers fund deals that grow sales rather than deals that would have sold anyway.
- Showed the incumbent model was effectively a sales ranking (0.997 correlation); shipped the new ranker for \~590K products to AI assistants through an internal MCP server.
- Designed a deal portfolio optimiser (causal lift + integer programming), +11% sales over popularity ranking offline.
]
#pad(left: 1.1em)[
#project[GenAI promotion insights for vendors]
- Initiated and built an LLM agent (Strands, Claude Sonnet) that turns promotion data into insights for vendors in Vendor Central, starting with which campaigns won them new customers.
- Designed its LLM-as-judge evaluation and the fix plan behind production, scaled from 18 pilot vendors to all.
]
#pad(left: 1.1em)[
#project[Causal impact estimation for vendor promotion programs]
- Researched and built Double ML causal models estimating the 90-day incremental sales of Amazon vendor programs (e.g. Subscribe & Save coupons and discounts), powering the recommendations vendors in the US and Japan use to decide which promotions to invest in.
- Diagnosed and fixed a SUTVA violation in the production pipeline, making several program effects significant.
- Built the platform’s new feature store, raising vendor coverage +20pp in North America and +16pp in Japan.
]
#pad(left: 1.1em)[
#project[Ultra-fast delivery demand forecasting & selection]
- Led science for the launch of an under-2-hour delivery service in Tokyo; researched and built the selection, catalogue matching and demand forecasting models that decide what each fulfilment centre stocks.
- Designed Japan’s first zip-code-level demand forecast, incl. a quantile model for new items (52% SMAPE).
]
#pad(left: 1.1em)[
#project[Search regionalisation and cost-to-serve reduction]
- Researched and designed Japan’s locality signal for search ranking to surface products that ship from nearby, under a company-wide initiative to cut cost-to-serve; foundation of a launch worth \$44M in annualised search sales.
- Showed in A/B tests that only 31.5% of orders shipped from the closest fulfilment centre, informing fixes.
- Defined “fast delivery” for Japan, triggering widgets in 7 more marketplaces (\$36.7M in sales over 28 days).
]
#pad(left: 1.1em)[
#project[Checkout shipping-option prediction & experimentation]
- Researched and built, with a US counterpart scientist, Japan’s first ML model predicting each customer’s preferred delivery option at checkout, replacing hundreds of static rules.
- Delivered \$28.5M in operational profit, 193 ms faster checkout and 32K fewer contacts in the A/B test.
]
#v(0.6em)
#block(breakable: false)[
#entry[Dentsu Inc.][Tokyo, Japan][Data Scientist, Data Technology Center][April 2019 – December 2021]
#pad(left: 1.1em)[
#project[Monalisa]
- Researched and built a scalable model predicting the click-through rate of ad campaigns (LightGBM + TF Hub embeddings), with a self-serve evaluation tool adopted org-wide.
]
]
#pad(left: 1.1em)[
#project[Trend Search]
- Researched and built a breakout-talent detection model on social media & TV signals with business managers, identifying talent 3–6 months ahead of traditional scouting; doubled early finds and led to long-term contracts.
]
#pad(left: 1.1em)[
#project[X-STACK]
- Led R&D for a customer lifetime value solution; validated and built a product recommendation algorithm from an NTT Research paper on AWS, now offered by Dentsu Digital to e-commerce clients.
]
#section[Papers]
- *“From Bounds to Probabilities: Distributional Sensitivity Analysis for Omitted Variable Bias in Causal Machine Learning”* (AMLC 2026, Decision Science Workshop) · Co-author \ Turns worst-case omitted-variable-bias bounds for Double ML into the probability an effect keeps its sign; authored the package and the nonlinear proof.
- *“Accelerated Double Machine Learning”* (Amazon internal conference, 2025) · Co-author \ GPU + Ray Double ML, 50x faster than production models and 2x faster than EconML; presented the AMLC 2025 tutorial with NVIDIA.
- *“Contextual Targeting for Defaulting: Defaulting Scheduled Delivery for Japan Marketplace”* (Amazon internal conference, 2025) · Author
- #link("https://arxiv.org/abs/2511.16905")[*“Predicting Talent Breakout Rate using Twitter and TV data”*] (JSAI, 2021) · Author
#section[Education]
#entry[American University in Bulgaria][Blagoevgrad, Bulgaria][B.S. in Computer Science][2016 – 2018]
#entry[Santa Monica College][Santa Monica, California][Transferred into the third year of the B.S.][2014 – 2016]
#section[Skills]
- Python, Spark-based large-scale data analysis, causal inference (DoubleML, EconML, causal forests), forecasting (LightGBM, XGBoost, TimesFM, Chronos), deep learning libraries.
- LLM agents and evaluation: Claude Code, MCP servers, Strands Agents, LLM-as-judge and golden test sets.
- Experience using AWS (SageMaker, EMR, Step Functions) and GCP solutions.
- Languages: Mongolian (native), English (fluent), Japanese (JLPT N2; presents technical work in Japanese).
