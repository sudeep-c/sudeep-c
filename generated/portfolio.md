# Generated portfolio summary

Source: `portfolio.yaml`

## Featured systems

### [Industry-Agents-Template](https://github.com/sudeep-c/Industry-Agents-Template)
You want a production-grade Google ADK v2.0 scaffold with guardrails, BigQuery controls, and showcase portal.

- **Mechanism:** `intent → ADK orchestrator → worker/critic + Model Armor → Cloud Run & portal`
- **Proof:** First proof: pytest tests/ && python3 scripts/scaffold_agent.py — zero secrets required locally.

### [NEXTGENMARKETER](https://github.com/sudeep-c/NEXTGENMARKETER)
You want specialized agents collaborating over private customer data without external cloud calls.

- **Mechanism:** `CSV datasets → ChromaDB RAG → 4 LangGraph agents → campaign JSON + Streamlit UI`
- **Proof:** First proof: python ingest.py && streamlit run streamlit_app_chat.py (100% local Ollama).

### [ML-Insurance-Claims-Severity-Prediction](https://github.com/sudeep-c/ML-Insurance-Claims-Severity-Prediction)
You want a clean tabular ML baseline comparing feature pipelines and ensemble loss predictors.

- **Mechanism:** `raw claims data → feature engineering → ensemble regressors → severity & loss eval`
- **Proof:** First proof: run the severity & loss notebooks against test_data_subset.csv.

### [agentic-robotics-field-guide](https://github.com/sudeep-c/agentic-robotics-field-guide)
You want vetted open-source repos, architecture teardowns, and ADK rebuilds with clear attribution.

- **Mechanism:** `ecosystem scan → practitioner verdict → teardowns & ADK ports → decision matrix`
- **Proof:** First proof: pick a use case from the ADK or Robotics matrix and jump straight to the vetted repo.
