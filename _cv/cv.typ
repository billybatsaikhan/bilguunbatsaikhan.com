#set document(title: "Billy Batsaikhan CV", author: "Bilguun Batsaikhan")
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

#text(size: 14pt, weight: "bold")[Billy Batsaikhan (Applied Scientist \@Amazon JP)] \
*Email*: #link("mailto:bilguunbatsaikhan88@gmail.com")[bilguunbatsaikhan88\@gmail.com] *Writing*: #link("https://www.bilguunbatsaikhan.com")[https://www.bilguunbatsaikhan.com]
#section[Professional experience]
#block(breakable: false)[
#entry[Amazon Japan G.K.][Tokyo, Japan][Applied Scientist, Japan Consumer Innovation][January 2022 – Present]
#project[Deal Demand Forecasting (Current)][Owning demand forecasting for deal events (e.g. Prime Day) in JP fashion, where buyers commit inventory months before each event.]
- Graded the existing central and promotion forecasts on 12 months of deal events at the lead times when buyers place orders, and showed the central forecast under-predicted the largest events by 35–65% one to ten weeks out. Traced idle stock back to manual commit buys that use the vendor’s suggested amount and no forecast.
- Built a blend of LightGBM, time-series foundation models (TimesFM, Chronos) and the central forecast, and an autonomous research loop on Claude Code that tests one forecasting change per run on SageMaker against a sealed holdout under a fixed compute budget.
- Impact: Demand forecasting became the first modelling focus of a high-priority org goal for deal events. Gave buyers my forecasts side by side with the existing forecasts for \~730K products ahead of a major sale event.
]
#block(breakable: false, above: 1.1em)[
#project[Causal Deal Recommendations][Researched and built a causal model that estimates the incremental sales of a deal per product segment, so category managers fund deals that grow sales rather than deals that would have sold anyway.]
- Showed the existing model was effectively a sales ranking (rank correlation of 0.997 with sales), so funding went to products that sell well even without a deal. Built the new ranker on EconML’s causal forests to correct for how managers pick deals, bringing the rank correlation with sales down to 0.22.
- Designed a deal portfolio optimiser that combines incremental-lift scores with integer linear programming under budget, slot and margin constraints, capturing \~11% more sales than popularity-based selection offline.
- Impact: Shipped the ranker for \~590K products to category managers’ AI assistants through an internal MCP server, and presented it to business teams in Japanese.
]
#block(breakable: false, above: 1.1em)[
#project[GenAI Promotion Insights][Initiated and built an LLM agent (Strands, Claude Sonnet) that turns promotion data into insights for vendors in Vendor Central, starting with whether each campaign brought new customers.]
- Designed the evaluation with a golden test set, rule-based checks and LLM-as-judge rubrics, and built a no-code app where PMs edit prompt sections and compare variants. Wrote the fix plan that makes every insight number match Vendor Central’s own numbers.
- Impact: The production pipeline is built on the plan and scaled from 18 pilot vendors to every assigned vendor; engineering now owns the production jobs.
]
#block(breakable: false, above: 1.1em)[
#project[GenAI & Agentic Workflows][Made AI coding agents part of my team’s science and served models to AI agents.]
- Created a shared skills package that works across Claude Code, Kiro and Cline, where colleagues now make most of the contributions; the org featured it in its all-hands. Gave a talk on Claude Code for data science to the core science team and wrote about my workflow on my blog.
- Served models to AI assistants as MCP tools (deal rankings, vendor metric attribution validated against production for 7 vendors), and built an MCP elicitation template that collects user feedback inside the chat, proposed as a standard for the org’s MCP servers.
]
#block(breakable: false, above: 1.1em)[
#project[Potential Sales Impact estimation][Architected and led development of a causal inference system leveraging Double Machine Learning to automate estimation of promotional impact.]
- Coordinated PMs, scientists, and engineers to build a hands-off-the-wheel causal impact estimation system. Led the design and mentored scientists and engineers on MLOps best practices via design doc reviews. Worked on a scalable automated evaluation of impact estimates across marketplaces.
- Impact: Found and fixed a bias in how the pipeline built treatment and control groups (a SUTVA violation), which moved multiple programs from no significant effect to a significant one. Built the new feature store, raising vendor coverage by \~20pp in NA and \~16pp in JP, and onboarded 2 Subscribe & Save programs, now live in the US & JP.
]
#block(breakable: false, above: 1.1em)[
#project[Ultra-Fast Delivery][Led science for the launch of a new under-2-hour delivery service for everyday essentials in Tokyo. Researched and built the selection algorithm that decides which products the new fulfilment centres stock, the core output that every dependent system and team (supply chain, last-mile delivery, category and fulfilment) built on.]
- Built the selection algorithm end to end, from candidate products to the final selection table, with storage and hazmat rules and a ranking by demand velocity and projected profitability. Analysed 500K+ offline products and 360K+ SKUs for pack-size optimisation with a GenAI extraction flow co-designed with our principal scientist.
- To feed the selection, matched offline retail data to Amazon products with JAN codes, pack-size checks and a price guardrail (72% accuracy at 44% coverage), and built JP’s first zip-code-level demand forecast by redistributing regional forecasts, with an XGBoost quantile model for the 11% of products with no sales history (52% SMAPE).
- Impact: The service launched in January 2025 on this selection. Caught over-forecasting in the pilot zip codes and shipped a demand recalibration.
]
#block(breakable: false, above: 1.1em)[
#project[Smart Defaulting][Led the design and end-to-end deployment of Amazon’s first ML-based checkout delivery defaulting system, replacing legacy rule-based logic.]
- Coordinated scientists and engineers across marketplaces to move the business rule-based default delivery method setting approach into ML-model-based defaulting. Used XGBoost + real-time inference hosted on SageMaker; implemented CI/CD, feature drift monitoring, and retraining strategy. Continuously served as a bridge among scientists, engineers, and PMs to improve communication between stakeholders.
- Impact: Led to -0.15% reduction in total time to checkout, 41% improvement in opt-out rate compared to the previous opt-out rate. As a side effect, increased revenue by \$28MM and profits by \$9.2MM. All results were statistically significant. Post-successful launch, defined a 3-year vision for global ML checkout defaulting and handed off the project to a junior scientist; worked with stakeholders to secure the headcount budget.
]
#block(breakable: false, above: 1.1em)[
#project[Regionalization][Improved JP fulfillment efficiency by integrating geospatial features into the search ranker.]
- Collaborated with scientists and engineers across marketplaces to implement a “locality/distance” signal in the Search ranking algorithm. Worked with topology and network experts to design what should be considered as close/far in JP. Owned stakeholder management, experiment design, model training, and integration to production.
- Impact: Our ranker is the current production algorithm serving all JP customers. We have observed statistically significant increase in shipped units from closeby FCs (finance estimated the reduction in ship distance to reduce ship costs by \$4MM/year). Collaborated with EU marketplace scientists to help them build their version of the model based on JP marketplace learnings. Handed off the project to a new member and mentored them for over a year which led them to come up with additional experiments in a different domain.
- Defined “fast” delivery for JP as 1-day or better, which became the trigger of fast-delivery widgets on product pages, later expanded to AU, MX and EU5 (\$36.7MM rolled-up sales over 28 days).
]
#v(1.2em)
#block(breakable: false)[
#entry[Dentsu Inc.][Tokyo, Japan][Data Scientist, Data Technology Center][April 2019 – December 2021]
#project[Monalisa][Monalisa is a solution for predicting the Click-Through-Rate (CTR) of ad campaigns.]
- Built scalable CTR prediction system using LightGBM + TF Hub embeddings; implemented self-serve model evaluation tool, now adopted org-wide.
]
#block(breakable: false, above: 1.1em)[
#project[Trend Search][Identified breakout talents 3–6 months ahead of traditional scouting using hybrid social media & TV signal detection.]
- Managed business managers and iteratively built the trend detection algorithm and a simple UI. As a result, we have identified 2x early talents and signed long-term promotional activity contracts.
]
#block(breakable: false, above: 1.1em)[
#project[X-STACK project][X-STACK is a digital advertising solution focused on predicting Customer Lifetime Value (LTV).]
- Led the R&D to explore possible improvements to the project. Validated the benefits of a product recommendation algorithm (paper by NTT Research). Implemented the research paper’s product recommendation algorithm in Python. Designed and deployed an end-to-end pipeline on AWS.
- Impact: The algorithm became one of the predictive solutions offered by Dentsu Digital to e-commerce clients.
]
#block(breakable: false)[
#section[Papers]
#block(above: 1.05em, below: 0.45em)[*“From Bounds to Probabilities: Distributional Sensitivity Analysis for Omitted Variable Bias in Causal Machine Learning” (AMLC 2026, Decision Science Workshop) - Author:*]
#block(above: 0.4em)[Extended our 2025 work on probabilistic omitted variable bias into a paper accepted as a workshop poster. The method turns the worst-case bias bound for Double ML into one score per program, the share of simulated missing covariates that keep the estimate positive, so a scientist reads 6 scores instead of 612 rows. Authored the Python package, drafted the proof for nonlinear confounding, and ran \~3,000 simulations plus validations on vendor programs.]
]
#block(breakable: false, above: 1.6em)[
#block(above: 1.05em, below: 0.45em)[*“Using Sensitivity Analysis to Probabilistically Analyze Omitted Variable Biases” (Amazon internal conference, 2025) - Co-author:*]
#block(above: 0.4em)[Collaborated with scientists across marketplaces to implement an algorithm for characterizing potential omitted variables bias in estimating average treatment effects using OLS or Double/Debiased Machine Learning. Owned and developed a three-part estimation approach: assigning probabilistic distributions to parameters, exploring different regression strategies, and estimating OVB distribution through Monte Carlo sampling. Conducted extensive numerical experiments and collected results demonstrating the methodology’s effectiveness using 17 Average Treatment Effects from an Amazon setting, successfully quantifying bias risk for decision-makers.]
]
#block(breakable: false, above: 1.6em)[
#block(above: 1.05em, below: 0.45em)[*“Accelerated Double Machine Learning” (Amazon internal conference, 2025) - Co-author:*]
#block(above: 0.4em)[Collaborated with scientists across marketplaces to design and implement a high-performance Python-based solution for Double/Debiased Machine Learning, achieving 50x speedup over existing production models and 2x faster processing than Microsoft’s EconML library. Developed GPU-accelerated implementation utilizing Ray for parallel computing, with novel optimization for multi-treatment scenarios. Built and executed comprehensive benchmarking across 76 diverse datasets (sellers, vendors, consumers), successfully reducing processing time to under one minute for mid-sized datasets. Results demonstrated significant performance gains in both single and multiple-treatment scenarios. Presented a tutorial on distributed and GPU-accelerated Double ML at AMLC 2025 with NVIDIA RAPIDS.]
]
#block(breakable: false, above: 1.6em)[
#block(above: 1.05em, below: 0.45em)[*“Contextual Targeting for Defaulting: Defaulting Scheduled Delivery for Japan Marketplace” (Amazon internal conference, 2025) - Author:*]
#block(above: 0.4em)[Collaborated with our counterpart scientist in the US to build the first ML-driven Checkout defaulting system. Around 15% of JP Prime customers selected a ship option different from the one they are defaulted to. We introduced Contextual Targeting for Defaulting to improve the Checkout experience for Amazon customers by transforming the current rule-based defaulting logic to an ML-based policy better aligned with customers’ preferences. Experiment results confirmed the significant improvement of ML-based approaches over the legacy rule-based DO defaulting method.]
]
#block(breakable: false, above: 1.6em)[
#block(above: 1.05em, below: 0.45em)[*“Predicting Talent Breakout Rate using Twitter and TV data” (JSAI, 2021) - Author:*]
#block(above: 0.4em)[Collaborated with Dentsu campaign managers to explore and compare different time series forecasting methodologies to predict rising talents based on Twitter and TV data. Analyzed and summarized the pros and cons of different methods. The paper can be found here: #link("https://doi.org/10.11517/pjsai.JSAI2020.0_1K3ES202")[https://doi.org/10.11517/pjsai.JSAI2020.0\_1K3ES202].]
]
#block(breakable: false)[
#section[Education]
- Bachelor of Computer Science from American University, Blagoevgrad, Bulgaria
- Santa Monica College, California, United States (transferred to American University)
]
