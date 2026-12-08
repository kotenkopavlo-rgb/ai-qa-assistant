# Roadmap

This roadmap is incremental. Implement and test one workflow at a time. Do not start the next major workflow until the current MVP functionality is implemented and tested. Deterministic local behavior remains the foundation throughout; optional AI integration is a later enhancement.

## Milestone 0: Project foundation (current)

- Document project goals, requirements, architecture, privacy expectations, and roadmap.
- Keep the repository free of application code and dependencies until implementation begins.

**Completion gate:** The project scope, MVP gates, planned output structure, and data-handling expectations are documented.

## Milestone 1: Python project setup

- Choose a simple local interface, likely a command-line entry point.
- Create the planned source package and tests directory when implementation starts.
- Add minimal Python project configuration and Windows setup instructions.
- Establish a local test command that requires no network access or external credentials.

**Completion gate:** The application starts locally, accepts sample input, and its test suite runs offline.

## Milestone 2: Test Case Generator (MVP workflow 1)

- Implement deterministic requirement-to-test-case behavior using simple rules or templates.
- Require one category (`purchase`, `payment`, `inventory`, `reward`, or `authentication`) for each Test Case Generator request, and map each supported category to its deterministic QA rule set.
- Keep requirement-based cases and additional category-driven risk-based suggestions in separate output groups. Verify every suggestion is labeled `rule_based_suggestion` with initial `needs_clarification` status.
- Add validation tests proving that missing or unsupported categories fail clearly and do not trigger fallback rules.
- Use the shared Findings, Assumptions, and Suggestions result convention where applicable.
- Add representative fixtures and automated tests for every acceptance criterion in `product-requirements.md` section 6.1.
- Verify source attribution (`requirement_based` or `rule_based_suggestion`), initial `needs_clarification` status, valid QA status updates, category-specific rule selection, and that suggestions are never presented as confirmed requirements. Do not emit `ai_generated_suggestion` in the MVP.

**Completion gate:** The Test Case Generator satisfies all of its acceptance criteria, its automated tests pass, and it works without network access or external API credentials. Do not begin Bug Report Analyzer implementation until this gate passes.

## Milestone 3: Bug Report Analyzer (MVP workflow 2)

- Implement deterministic missing-field checks, follow-up questions, and evidence-aware review.
- Add representative fixtures and automated tests for every acceptance criterion in `product-requirements.md` section 6.2.
- If analysis generates a test case or additional scenario, verify its source and QA status and ensure suggestions are not described as confirmed requirements.

**Completion gate:** The Bug Report Analyzer satisfies all of its acceptance criteria, its automated tests pass, and it works without network access or external API credentials. The MVP is complete only when this gate and the Test Case Generator gate both pass. Do not begin another major workflow before both MVP gates pass.

## Milestone 4: Remaining deterministic workflows

After both MVP gates pass, implement one workflow at a time:

1. Application Log Analyzer.
2. API Testing Support (analysis only; no requests to application endpoints).
3. Regression Checklist Creator.

For each workflow, first implement its deterministic behavior, then add fixtures and automated tests for every acceptance criterion in `product-requirements.md` before moving to the next workflow.

**Completion gate:** Each workflow satisfies its acceptance criteria and its local automated tests pass before work starts on the next workflow.

## Milestone 5: Optional AI-provider integration

- Add a small provider interface only when a concrete workflow benefits from it.
- Require explicit user opt-in and disclose what content is sent and to which provider.
- Keep provider configuration and credentials separate from workflow logic and source control.
- Document data handling, retention considerations, costs, and limitations.
- Use mocked provider responses in automated tests; keep tests runnable without network access or credentials.
- Preserve useful deterministic behavior when AI is disabled or unavailable.

**Completion gate:** A user can explicitly enable a documented provider-backed path, while deterministic workflows and the test suite remain usable offline without credentials.

## Milestone 6: Usability and portfolio polish

- Improve input validation and non-sensitive error messages.
- Add sample inputs and example outputs.
- Review Windows setup instructions, privacy guidance, and workflow limitations.
- Consider an interface or integrations only after validating the core workflows.

**Completion gate:** A new reader can understand the project, run supported workflows locally, and see how behavior is designed and tested.

## Learning approach

For each workflow, make one small change at a time: understand its acceptance criteria, sketch the data flow, implement deterministic behavior, add or update tests, and document what was learned. Move to the next major workflow only after the current workflow is implemented and tested. Frameworks and integrations should solve a demonstrated need rather than lead the design.
