# Product Requirements

## 1. Product overview

AI-QA-Assistant is a learning-focused portfolio project that helps QA engineers turn project information into useful testing artifacts and analysis. The first implementation uses deterministic Python logic. Optional AI-powered assistance may be added later, but no workflow may require an AI provider to remain useful. The engineer remains responsible for reviewing results and deciding what to test or report.

## 2. Target users

The primary user is a QA engineer who works with requirements, bug reports, application logs, APIs, and regression testing. The project should be approachable to a developer learning Python and AI agent development, and useful as a demonstrable portfolio project.

## 3. Goals

- Reduce the effort needed to draft and organize routine QA artifacts.
- Help identify ambiguity, missing context, and potential coverage gaps.
- Keep outputs structured so they can be reviewed and adapted to a project workflow.
- Build the system in small, understandable steps that demonstrate sound engineering practices.

## 4. Processing modes

- **Rule-based:** Uses explicit Python checks, parsing, and templates. It is deterministic for the same input and does not require a network connection or external credentials.
- **AI-powered:** Uses a configured external AI provider to generate or analyze content. This mode is optional, explicitly enabled by the user, and may transmit selected input to that provider.
- **Hybrid:** Uses deterministic validation and structure around optional AI-generated content. The deterministic path remains available if AI is disabled or unavailable.

Every planned capability must have a useful deterministic mode. The Test Case Generator and Bug Report Analyzer are the MVP. The other three capabilities start only after both MVP workflows pass their completion gates.

## 5. Scenario provenance and QA decisions

Every generated test case or additional scenario must include a `source` value and a `qa_status` value:

- `requirement_based` — directly derived from the provided requirement. The output should identify the requirement detail or acceptance criterion that supports it when available.
- `rule_based_suggestion` — proposed using deterministic QA heuristics and not stated directly in the requirement.
- `ai_generated_suggestion` — proposed by an AI model. This is reserved for future functionality and is not implemented or used by the current MVP.

The `qa_status` value must be one of:

- `approved`
- `rejected`
- `needs_clarification`

Generated scenarios start with `needs_clarification` until a QA engineer reviews and changes the status. The tool records the decision in the current result/session; it does not approve scenarios on behalf of the QA engineer. This status does not persist to disk by default. Source describes where a scenario came from, while status describes the QA engineer's decision about it.

Assumptions, inferred details, and suggestions must never be represented as confirmed product requirements. Only content directly supported by the supplied requirement may be labeled `requirement_based`. Rule-based or future AI-generated scenarios remain suggestions even when they are useful or later approved for testing.

## 6. Planned capabilities and acceptance criteria

Acceptance criteria describe observable behavior. Tests should use representative local fixtures and verify output properties rather than require exact prose where wording can vary.

### 6.1 Test Case Generator — MVP

**Input:** A requirement or feature description, a required functionality category, and optionally acceptance criteria and constraints. Supported category values are `purchase`, `payment`, `inventory`, `reward`, and `authentication`. The QA engineer selects exactly one supported category for a generation request.

**Deterministic output:** Keep requirement-based test cases separate from additional category-driven risk-based suggestions. Requirement-based cases contain a title, preconditions, steps, expected result, `source: requirement_based`, and `qa_status`. Additional suggestions are generated only by the deterministic QA rules associated with the selected category; each has `source: rule_based_suggestion` and initially has `qa_status: needs_clarification`. Do not merge a suggestion into, or present it as part of, the source requirement-based case. Suggestions and assumptions are not confirmed product requirements.

**Acceptance criteria:**

1. The workflow requires a non-empty requirement and exactly one selected supported category.
2. Given a non-empty requirement with at least one acceptance criterion and a supported category, the workflow returns at least one requirement-based test case with a non-empty title, preconditions field, one or more steps, and a non-empty expected result. It labels that case `requirement_based` and identifies the supporting requirement detail or acceptance criterion when available.
3. Requirement-based cases are presented in a distinct output group from additional rule-based suggestions; suggestions do not alter or get folded into the requirement-based cases.
4. The selected category determines the deterministic QA rule set used for additional risk-based suggestions. Rules for unselected categories are not applied.
5. Each additional suggestion has `source: rule_based_suggestion` and initially has `qa_status: needs_clarification`.
6. An unsupported, unknown, or missing category is rejected with a clear validation error. The workflow does not silently select a default category or apply another category's rules.
7. Given a requirement missing acceptance criteria or containing an ambiguity needed to define expected behavior, the result identifies that gap under Assumptions or Suggestions and does not present an invented criterion as a supplied fact.
8. Given empty or whitespace-only requirement input, the workflow returns a clear validation error without echoing sensitive input.
9. The same requirement and category produce the same deterministic result. The workflow works without network access or external API credentials.
10. Every generated case or suggestion has an allowed `source` value and a `qa_status` value from the defined set. The MVP emits `requirement_based` and `rule_based_suggestion`; it does not emit `ai_generated_suggestion`.
11. A rule-based suggestion or assumption is never labeled or described as a confirmed product requirement.
12. The workflow passes its automated acceptance tests.

### 6.2 Bug Report Analyzer — MVP

**Input:** A report that may include a title, description, reproduction steps, expected and actual behavior, environment, and attachment descriptions as text.

**Deterministic output:** A structured review of missing or unclear fields, evidence-based observations, follow-up questions, and suggestions for improving the report. It does not claim a confirmed root cause without supplied evidence.

**Acceptance criteria:**

1. Given a report missing reproduction steps or expected/actual behavior, the result identifies each missing field in Findings and provides at least one relevant follow-up question under Suggestions.
2. Given a report containing those fields, the analyzer does not incorrectly mark them as missing.
3. A root cause is described as confirmed only when the input explicitly supplies supporting evidence; otherwise, possible causes are omitted or labeled as hypotheses.
4. Given empty or whitespace-only input, the workflow returns a clear validation error without echoing sensitive input.
5. The same input produces the same deterministic result when AI mode is disabled.
6. The workflow passes its automated acceptance tests and works without network access or external API credentials.
7. Any test case or additional scenario generated during analysis includes a valid `source` and `qa_status`; the MVP does not emit `ai_generated_suggestion`.
8. Generated suggestions and assumptions are not presented as confirmed product requirements.

### 6.3 Application Log Analyzer — Later workflow

**Input:** A text excerpt or user-provided log content, with optional time range, environment, and incident context.

**Deterministic output:** A summary of recognized errors and patterns, relevant timestamps or excerpts, and suggested next checks. Observations are separated from hypotheses. The output does not imply that an excerpt represents the complete system history.

**Acceptance criteria:**

1. Given a fixture with timestamped error entries, the result identifies the recognized entries and preserves their timestamps.
2. Given a fixture with no recognized errors, the result states that none were recognized rather than inventing an error.
3. Any proposed relationship between entries is labeled as a hypothesis or suggestion, not a confirmed cause.
4. The result makes clear that conclusions apply only to the supplied excerpt.
5. Empty or malformed input produces a clear error without exposing sensitive content.

### 6.4 API Testing Support — Later workflow

**Input:** User-provided endpoint details, request and response examples, schema, or observed behavior.

**Deterministic output:** Suggested test ideas and a review of supplied data. This is analysis and preparation only; the application does not send requests to the endpoint.

**Acceptance criteria:**

1. Given an endpoint description and request/response example, the result provides at least one positive and one negative test idea tied to supplied details.
2. Boundary or authorization cases are suggested only when the input provides enough context; otherwise, missing context is stated under Assumptions or Suggestions.
3. Each test idea identifies the behavior to check and an expected result or observable condition.
4. The workflow makes no network request to the described application endpoint.
5. Empty or malformed input produces a clear error without exposing sensitive content.

### 6.5 Regression Checklist Creator — Later workflow

**Input:** A feature description, change summary, requirement, affected areas, and known risks.

**Deterministic output:** A concise, grouped checklist. Items based on explicit supplied context are distinguishable from inferred suggestions.

**Acceptance criteria:**

1. Given a change summary naming affected areas, the checklist contains at least one check for each named area.
2. Each checklist item is linked to a supplied requirement, change detail, or risk when one is available.
3. Inferred areas are labeled as suggestions and are not presented as confirmed affected scope.
4. Empty input produces a clear validation error without exposing sensitive content.

## 7. Consistent result format

Workflow results use these sections where applicable:

- **Findings:** Observations supported directly by the supplied input or deterministic checks.
- **Assumptions:** Information the workflow had to infer or treat as unknown. Do not present assumptions as facts.
- **Suggestions:** Follow-up questions, test ideas, or recommended next actions.

A section may contain “None” or an empty list when there is nothing to report. Workflow-specific data, such as test cases or checklist items, should be structured and associated with these sections where appropriate. Each generated test case or additional scenario also carries its `source` and `qa_status` fields. These fields do not replace Findings, Assumptions, and Suggestions: they record provenance and QA disposition for the individual scenario. Validation errors should be clear and must not reproduce sensitive input.

For the Test Case Generator, present `requirement_based` cases and `rule_based_suggestion` items in separate groups, each carrying its source and QA status. The selected category should be included as request/result context so the applied deterministic rule set is clear.

## 8. Shared quality requirements

- Outputs are readable, consistently structured, and easy to copy into QA tools.
- Source-supported findings, assumptions, and suggestions remain distinguishable.
- Missing information that affects the result is identified.
- Assumptions and suggestions are never represented as confirmed product requirements.
- Every generated test case or additional scenario has an allowed source and QA decision status.
- The assistant does not replace human review, product decisions, or exploratory testing.
- Deterministic behavior is locally testable and does not require network access.
- Errors are explained in plain language without exposing sensitive input.

## 9. Privacy and security requirements

- Deterministic processing is local. Input may remain in memory during the current processing session.
- Do not persist user input or results to disk by default.
- Do not include raw user input, credentials, tokens, or other sensitive content in logs or error messages. Logs, if added, should contain only operational metadata needed for troubleshooting.
- Tell users to redact secrets and personal or proprietary data before submitting content.
- Validate input and impose reasonable size limits so malformed or excessively large content is handled safely.
- Treat submitted text as untrusted data. Do not execute it or interpret it as application instructions.
- The API Testing Support workflow analyzes supplied details only; it does not send requests.
- External AI-provider use is disabled by default and requires explicit user opt-in. Before sending content, disclose what will be sent and to which provider.
- Keep API credentials in local environment configuration or another suitable secret store. Never commit credentials or include them in logs, errors, or generated results.
- Before enabling a real provider, document its data handling, retention considerations, and the project’s transfer behavior.

## 10. Initial scope and MVP completion gates

The project is a local Python learning project. The MVP consists of the Test Case Generator and Bug Report Analyzer. Each must satisfy all acceptance criteria in sections 6.1 and 6.2, and its automated tests must pass. Both workflows must work without network access or external API credentials. Do not start the next major workflow until the current MVP functionality is implemented and tested; in particular, do not begin later workflows until both MVP gates are met.

The initial scope excludes Jira integration, automatic test execution, browser or mobile device control, production log ingestion, and requests to application APIs. Optional AI-provider integration is a later milestone and is not required to pass the MVP gates.
