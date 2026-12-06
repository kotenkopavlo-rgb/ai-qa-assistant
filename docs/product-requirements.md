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

## 5. Planned capabilities and acceptance criteria

Acceptance criteria describe observable behavior. Tests should use representative local fixtures and verify output properties rather than require exact prose where wording can vary.

### 5.1 Test Case Generator — MVP

**Input:** A requirement or feature description, optionally with acceptance criteria and constraints.

**Deterministic output:** One or more structured cases containing a title, preconditions, steps, and expected result, plus identified assumptions and suggestions where applicable.

**Acceptance criteria:**

1. Given a non-empty requirement with at least one acceptance criterion, the workflow returns at least one test case with a non-empty title, preconditions field, one or more steps, and a non-empty expected result.
2. Given a requirement missing acceptance criteria or containing an ambiguity needed to define expected behavior, the result identifies that gap under Assumptions or Suggestions and does not present an invented criterion as a supplied fact.
3. Given empty or whitespace-only input, the workflow returns a clear validation error without echoing sensitive input.
4. The same input produces the same deterministic result when AI mode is disabled.
5. The workflow passes its automated acceptance tests and works without network access or external API credentials.

### 5.2 Bug Report Analyzer — MVP

**Input:** A report that may include a title, description, reproduction steps, expected and actual behavior, environment, and attachment descriptions as text.

**Deterministic output:** A structured review of missing or unclear fields, evidence-based observations, follow-up questions, and suggestions for improving the report. It does not claim a confirmed root cause without supplied evidence.

**Acceptance criteria:**

1. Given a report missing reproduction steps or expected/actual behavior, the result identifies each missing field in Findings and provides at least one relevant follow-up question under Suggestions.
2. Given a report containing those fields, the analyzer does not incorrectly mark them as missing.
3. A root cause is described as confirmed only when the input explicitly supplies supporting evidence; otherwise, possible causes are omitted or labeled as hypotheses.
4. Given empty or whitespace-only input, the workflow returns a clear validation error without echoing sensitive input.
5. The same input produces the same deterministic result when AI mode is disabled.
6. The workflow passes its automated acceptance tests and works without network access or external API credentials.

### 5.3 Application Log Analyzer — Later workflow

**Input:** A text excerpt or user-provided log content, with optional time range, environment, and incident context.

**Deterministic output:** A summary of recognized errors and patterns, relevant timestamps or excerpts, and suggested next checks. Observations are separated from hypotheses. The output does not imply that an excerpt represents the complete system history.

**Acceptance criteria:**

1. Given a fixture with timestamped error entries, the result identifies the recognized entries and preserves their timestamps.
2. Given a fixture with no recognized errors, the result states that none were recognized rather than inventing an error.
3. Any proposed relationship between entries is labeled as a hypothesis or suggestion, not a confirmed cause.
4. The result makes clear that conclusions apply only to the supplied excerpt.
5. Empty or malformed input produces a clear error without exposing sensitive content.

### 5.4 API Testing Support — Later workflow

**Input:** User-provided endpoint details, request and response examples, schema, or observed behavior.

**Deterministic output:** Suggested test ideas and a review of supplied data. This is analysis and preparation only; the application does not send requests to the endpoint.

**Acceptance criteria:**

1. Given an endpoint description and request/response example, the result provides at least one positive and one negative test idea tied to supplied details.
2. Boundary or authorization cases are suggested only when the input provides enough context; otherwise, missing context is stated under Assumptions or Suggestions.
3. Each test idea identifies the behavior to check and an expected result or observable condition.
4. The workflow makes no network request to the described application endpoint.
5. Empty or malformed input produces a clear error without exposing sensitive content.

### 5.5 Regression Checklist Creator — Later workflow

**Input:** A feature description, change summary, requirement, affected areas, and known risks.

**Deterministic output:** A concise, grouped checklist. Items based on explicit supplied context are distinguishable from inferred suggestions.

**Acceptance criteria:**

1. Given a change summary naming affected areas, the checklist contains at least one check for each named area.
2. Each checklist item is linked to a supplied requirement, change detail, or risk when one is available.
3. Inferred areas are labeled as suggestions and are not presented as confirmed affected scope.
4. Empty input produces a clear validation error without exposing sensitive content.

## 6. Consistent result format

Workflow results use these sections where applicable:

- **Findings:** Observations supported directly by the supplied input or deterministic checks.
- **Assumptions:** Information the workflow had to infer or treat as unknown. Do not present assumptions as facts.
- **Suggestions:** Follow-up questions, test ideas, or recommended next actions.

A section may contain “None” or an empty list when there is nothing to report. Workflow-specific data, such as test cases or checklist items, should be structured and associated with these sections where appropriate. Validation errors should be clear and must not reproduce sensitive input.

## 7. Shared quality requirements

- Outputs are readable, consistently structured, and easy to copy into QA tools.
- Source-supported findings, assumptions, and suggestions remain distinguishable.
- Missing information that affects the result is identified.
- The assistant does not replace human review, product decisions, or exploratory testing.
- Deterministic behavior is locally testable and does not require network access.
- Errors are explained in plain language without exposing sensitive input.

## 8. Privacy and security requirements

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

## 9. Initial scope and MVP completion gates

The project is a local Python learning project. The MVP consists of the Test Case Generator and Bug Report Analyzer. Each must satisfy all acceptance criteria in sections 5.1 and 5.2, and its automated tests must pass. Both workflows must work without network access or external API credentials. Do not start the next major workflow until the current MVP functionality is implemented and tested; in particular, do not begin later workflows until both MVP gates are met.

The initial scope excludes Jira integration, automatic test execution, browser or mobile device control, production log ingestion, and requests to application APIs. Optional AI-provider integration is a later milestone and is not required to pass the MVP gates.
