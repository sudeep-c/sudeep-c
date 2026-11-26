<p align="center">
  <img src="assets/hero.svg" width="100%" alt="Sudeep Chakraborty — Agentic AI, Google ADK, Robotics & Applied ML" />
</p>

# Sudeep Chakraborty

I build agentic AI systems with **Google ADK** and explore where reasoning models meet **Robotics & Embodied AI** — keeping tools guarded, workflows inspectable, and results reproducible.

[LinkedIn](https://www.linkedin.com/in/sudeep-chakraborty/) ·
[Portfolio Page](https://sudeep-c.github.io/sudeep-c/) ·
[Repository Directory](PORTFOLIO.md)

## Three places to start

### Industry-Agents-Template: production multi-agent fleets on Google ADK v2.0

<p>
  <a href="https://github.com/sudeep-c/Industry-Agents-Template">
    <img src="assets/projects/industry-agents-template.svg" width="100%" alt="Industry-Agents-Template architecture pipeline" />
  </a>
</p>

An enterprise multi-agent scaffolding blueprint built on **Google ADK v2.0** and Gemini, combining a Worker-Critic execution loop, Google Cloud Model Armor guardrails, OpenTelemetry tracing, defensive read-only BigQuery tools, and an interactive showcase portal.

**First proof:** run the local test suite (`pytest tests/ agents/_template/tests/`) and scaffold a domain agent via `python3 scripts/scaffold_agent.py` — no cloud credentials required to inspect and verify the template locally.

[Repository & quickstart](https://github.com/sudeep-c/Industry-Agents-Template) ·
[Runbook](https://github.com/sudeep-c/Industry-Agents-Template/blob/main/INSTRUCTION.md)

---

### NEXTGENMARKETER: local-first multi-agent campaign orchestration

<p>
  <a href="https://github.com/sudeep-c/NEXTGENMARKETER">
    <img src="assets/projects/nextgenmarketer.svg" width="100%" alt="NEXTGENMARKETER architecture pipeline" />
  </a>
</p>

A privacy-first multi-agent marketing strategist orchestrated with **LangGraph** over **ChromaDB** RAG namespaces and local **Ollama** inference. Four specialized agents (Sentiment, Purchase, Campaign, and Marketer) collaborate to produce structured JSON campaign proposals in a Streamlit interface.

**First proof:** run `python ingest.py` on the sample CSV datasets and launch `streamlit run streamlit_app_chat.py` to test multi-agent routing completely locally.

[Repository & quickstart](https://github.com/sudeep-c/NEXTGENMARKETER)

---

### ML-Insurance-Claims-Severity-Prediction: applied tabular ensemble modeling

<p>
  <a href="https://github.com/sudeep-c/ML-Insurance-Claims-Severity-Prediction">
    <img src="assets/projects/ml-insurance-claims.svg" width="100%" alt="ML-Insurance-Claims-Severity-Prediction architecture pipeline" />
  </a>
</p>

An end-to-end supervised machine learning project tackling insurance claims severity prediction through structured feature engineering, ensemble regression models, and loss evaluation on real tabular data.

**First proof:** open the severity and loss prediction notebooks and evaluate against the included `test_data_subset.csv`.

[Repository & notebooks](https://github.com/sudeep-c/ML-Insurance-Claims-Severity-Prediction)

---

## Find what you need

| You need to… | Start with | Evaluate first |
|---|---|---|
| Scaffold governed Google ADK v2.0 agent fleets | [Industry-Agents-Template](https://github.com/sudeep-c/Industry-Agents-Template) | Worker-Critic loop, Model Armor & local tests |
| Run a local-first multi-agent RAG system (no cloud keys) | [NEXTGENMARKETER](https://github.com/sudeep-c/NEXTGENMARKETER) | `ingest.py` + LangGraph routing across 4 agents |
| Study an applied tabular ensemble ML baseline | [ML-Insurance-Claims-Severity-Prediction](https://github.com/sudeep-c/ML-Insurance-Claims-Severity-Prediction) | Feature pipeline & loss prediction notebooks |
| Find vetted Google ADK, MCP & Robotics repos/teardowns | [agentic-robotics-field-guide](https://github.com/sudeep-c/agentic-robotics-field-guide) | Decision matrix & architecture teardowns |
| Browse earlier preserved data science & sandbox repos | [Repository Directory](PORTFOLIO.md) | Separated cleanly from active flagships |

## Pillar → repository map

<p align="center">
  <img src="assets/lineage.svg" width="100%" alt="Focus pillars to repository lineage map" />
</p>

## Currently exploring

- **Agentic AI with Google ADK & MCP:** typed tool contracts, policy guardrails, and reproducible evaluation suites.
- **Robotics & Embodied AI:** bridging Gemini / Google ADK reasoning loops with simulation environments (ROS 2 / LeRobot / MuJoCo) for verifiable actuation.
- **Curated Community Teardowns:** dissecting standout open-source AI & robotics repos with credit to original authors and clean ADK reference builds.

## Activity

<div align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=sudeep-c&bg_color=00000000&color=8b949e&line=3fb950&point=58a6ff&area=true&area_color=238636&hide_border=true&custom_title=Rolling%20engineering%20activity" width="100%" alt="GitHub activity graph" />
</div>

## How I judge the work

First proof before architecture tours. Guarded tools before autonomous action. Reproducible evaluations before claims. Clear upstream attribution when curating or extending community work.

[Repository Directory](PORTFOLIO.md) ·
[LinkedIn](https://www.linkedin.com/in/sudeep-chakraborty/) ·
[Browse all repositories](https://github.com/sudeep-c?tab=repositories)
