# Architecture

## 1. Architecture goals

The first implementation should be easy to read and modify while leaving room for additional QA workflows. The architecture favors ordinary Python modules and explicit data flow. It avoids choosing an agent framework, web framework, database, or model provider before a working use case requires one.

All workflows must provide useful deterministic behavior. AI assistance is optional and must not be required for the MVP or for local tests.

## 2. Planned high-level flow

```text
QA engineer provides a requirement and selects a task
                    │
                    ▼
        Application entry point
        validates input and category
                    │
                    ▼
          Focused QA workflow
        Test Case Generator receives
        one required supported category
                    │
          ┌─────────┴──────────┐
          ▼                    ▼
 Deterministic rules      Optional AI provider
 and templates            only when explicitly
 (default path)           enabled by the user
          │                    │
          └─────────┬──────────┘
                    ▼
       Structured result for review
       Findings / Assumptions / Suggestions
       Requirement-based cases and
       category-rule suggestions separate
       Each scenario: source + qa_status
```

The deterministic path is the default and works without network access or credentials. The optional AI branch may be added later. If the provider is disabled or unavailable, deterministic functionality remains available; provider failures should produce a clear, non-sensitive error and must not expose submitted content.

## 3. Planned source layout

These directories are planned for implementation and are not created yet. The MVP starts with the first two workflows; later workflows are not started until the MVP completion gates pass.

```text
src/ai_qa_assistant/
├── requirements/     # Test Case Generator (MVP)
├── bugs/             # Bug Report Analyzer (MVP)
├── logs/             # Log Analyzer (later)
├── api_testing/      # API analysis and test suggestions (later; no requests)
└── regression/       # Regression Checklist Creator (later)
```

The top-level application entry point and shared modules will be added when implementation begins and their responsibilities are concrete. A small shared layer may hold common input/output models, validation, configuration, and a provider interface if actual reuse justifies it. Shared abstractions should not be introduced preemptively.

## 4. Responsibility boundaries

- **Entry point:** Accepts user input, performs boundary validation, and selects the requested workflow.
- **Feature modules:** Contain workflow-specific deterministic rules, templates, and output construction. Each workflow should be understandable and testable independently.
- **Result structure:** Uses Findings, Assumptions, and Suggestions where applicable, with workflow-specific structured content.
- **Scenario provenance and decision:** Every generated test case or additional scenario carries a `source` and `qa_status`. Allowed sources are `requirement_based`, `rule_based_suggestion`, and `ai_generated_suggestion`; the last is reserved for future AI functionality and is not emitted by the MVP. Allowed QA statuses are `approved`, `rejected`, and `needs_clarification`. New scenarios start at `needs_clarification` until a QA engineer records a decision in the current result/session. Source identifies origin; status records the QA decision. The status is not persisted to disk by default.
- **Requirement integrity:** Only details directly supported by supplied requirements may be labeled `requirement_based`. Assumptions and suggestions must remain labeled as such and must never be presented as confirmed product requirements. Approval for testing does not change a suggestion's source or make it a product requirement.
- **Test Case Generator category selection:** The QA engineer must select exactly one supported category: `purchase`, `payment`, `inventory`, `reward`, or `authentication`. Missing, unknown, or unsupported categories are rejected with a clear validation error; there is no implicit default or fallback category.
- **Category-specific rule selection:** The Test Case Generator routes the selected category to that category's deterministic QA rule set. Only rules associated with the selected category are applied. Keep the requirement-derived case group separate from additional risk-based rule suggestions. Every additional suggestion is labeled `rule_based_suggestion` and starts with `qa_status: needs_clarification`. The MVP does not use an AI provider or emit `ai_generated_suggestion`.
- **Optional AI provider interface:** Isolates provider-specific calls from workflow logic. It is disabled unless the user explicitly enables and configures it. Tests use a local fake or stub; tests and MVP behavior do not depend on credentials or network access.
- **Tests:** Verify acceptance criteria and important input/output cases locally. The next major workflow is not started until the current MVP functionality is implemented and tested.
- **Documentation:** Records product scope, design decisions, setup, data handling, and limitations.

## 5. Data, privacy, and security

Input may remain in memory during the current processing session. The application does not persist input or results to disk by default. Raw input, credentials, tokens, and other sensitive content must not appear in logs or error messages. Any logs should be limited to non-sensitive operational metadata needed for troubleshooting.

Users should be told to redact secrets and personal or proprietary data. Validate inputs and apply reasonable size limits. Treat submitted text as untrusted data: do not execute it or treat it as application instructions. The API Testing Support workflow analyzes supplied API details and never sends requests to those endpoints.

External data transfer is limited to a future, explicitly enabled AI-provider branch. Before sending content, disclose what will be sent and which provider will receive it. Keep provider credentials in local environment configuration or a suitable secret store; never commit or log them. Document provider data-handling and retention considerations before enabling a real integration.

## 6. Error handling and output

Validate inputs at the boundary and explain how to correct invalid input without echoing the submitted content. Workflow results use predictable structures so they are easy to display, copy, and test. Findings must be grounded in supplied content or deterministic checks; assumptions and suggestions must be labeled. Provider errors must not make the deterministic workflow unusable.

## 7. Decisions deferred

The following choices remain open until implementation requirements make them concrete:

- Initial local interface, likely a command-line interface.
- Specific AI provider, model, or agent framework.
- Whether and when to add persistence or integrations.
- Exact shared data models and serialization format.
- Exact input size limits, to be set and documented during implementation.

Deferring these choices keeps early work focused on the two MVP workflows and basic Python design.
