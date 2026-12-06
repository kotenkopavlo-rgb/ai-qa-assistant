# AI-QA-Assistant

AI-QA-Assistant is a learning-focused portfolio project for building a practical QA assistant. Its initial workflows use deterministic Python logic so they are useful without network access, external API credentials, or an AI provider. Optional AI-powered assistance may be added later, with explicit user opt-in.

The assistant helps QA engineers organize and analyze information while keeping the engineer in control of testing decisions. AI-generated output is a draft for human review.

## Planned capabilities

| Capability | First implementation | Initial priority |
| --- | --- | --- |
| Test Case Generator | Deterministic rules and templates; optional AI assistance later | MVP |
| Bug Report Analyzer | Deterministic checks and structured review; optional AI assistance later | MVP |
| Log Analyzer | Deterministic parsing and summaries; optional AI assistance later | Later workflow |
| API Testing Support | Analyze supplied API details and suggest tests; do not send requests | Later workflow |
| Regression Checklist Creator | Deterministic checklist generation; optional AI assistance later | Later workflow |

## Project status

This repository is at the planning and documentation stage. It has no application code or dependencies yet. The initial architecture and requirements are described in [`docs/`](docs/).

## Planned project structure

The following is a future structure, not a set of directories created in this documentation step:

```text
AI-QA-Assistant/
├── README.md
├── docs/
│   ├── product-requirements.md
│   ├── architecture.md
│   └── roadmap.md
├── src/
│   └── ai_qa_assistant/
│       ├── requirements/
│       ├── bugs/
│       ├── logs/
│       ├── api_testing/
│       └── regression/
└── tests/
```

The feature packages and `tests/` directory will be introduced when implementation begins. They do not exist yet.

## Documentation

- [Product requirements](docs/product-requirements.md) define the users, capabilities, acceptance criteria, and scope.
- [Architecture](docs/architecture.md) explains the planned components, data flow, and design decisions.
- [Roadmap](docs/roadmap.md) defines the incremental implementation milestones and completion gates.

## Development principles

- Use Python as the primary language when implementation begins.
- Build and test one workflow at a time; do not start the next major workflow until the current MVP functionality is implemented and tested.
- Keep modules small and focused on QA workflows.
- Prefer understandable components and explicit data flow over premature framework choices.
- Provide useful deterministic behavior without an AI provider. Keep AI integration optional.
- Treat AI output as a suggestion that a QA engineer reviews.
- Keep secrets and private project data out of source control.
- Document decisions and add tests as features are implemented.

## Privacy and network use

The initial deterministic workflows process submitted content locally. Input may remain in memory during the current processing session, but input and results are not persisted to disk by default. Raw sensitive input must not appear in error messages or logs. Users should redact secrets and personal or proprietary data before submitting content.

The API Testing Support workflow analyzes user-provided details and does not send requests to an application API. Future AI-provider use must be explicitly enabled, disclose what content is sent and to which provider, and use credentials kept outside source control.

## Future setup

There are no setup commands yet because the project has no application code or dependencies. Setup instructions will be added with the first implementation milestone.
