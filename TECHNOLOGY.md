# Technology & Engineering Standards

## Guiding rule

Choose the simplest technology that satisfies the product's functional, security, performance, deployment, and maintenance requirements.

There is no mandatory company-wide programming language.

## Technology landscape

| Technology | Potential use cases |
| --- | --- |
| Python | AI, data processing, automation, backend services |
| TypeScript / JavaScript | Web applications, APIs, tooling, cross-platform interfaces |
| Go | Network services, infrastructure tools, concurrent services |
| Rust | Performance-sensitive components, systems software, secure tooling |
| C / C++ | Systems programming, native applications, game engines |
| C# | .NET services, desktop applications, games |
| Java / Kotlin | Backend systems and Android applications |
| Swift | Native Apple platform applications |
| Dart | Flutter applications |
| PHP / Ruby | Web applications and services where appropriate |
| SQL | Relational data modeling and querying |
| Bash / PowerShell | Linux and Windows automation |
| Lua | Embedded scripting and extensibility |

This list is illustrative, not exhaustive.

## Architecture

- Prefer modular designs with clear boundaries.
- Avoid distributed systems until actual scale or isolation requirements justify them.
- Define interfaces and data ownership explicitly.
- Keep configuration separate from source code.
- Use migrations for database schema changes.
- Design integrations to fail safely and observably.

## Security baseline

- Never commit passwords, API keys, tokens, private certificates, or production secrets.
- Use environment variables or an appropriate secrets manager.
- Validate inputs at trust boundaries.
- Apply least privilege to users, services, and automation.
- Use supported dependencies and review security advisories.
- Protect personal data and minimize its collection.
- Provide secure defaults and document sensitive configuration.
- Do not run experiments against systems without authorization.

## Quality baseline

Each maintained product should define:

- Setup and reproducible development environment.
- Automated tests for critical behavior.
- Formatting and linting conventions.
- CI checks appropriate to its stack.
- Dependency and license review.
- Versioning and release notes.
- Backup, recovery, and operational guidance where applicable.

## Technology decision records

Significant choices should be captured in `decisions/` using the template in `decisions/0000-template.md`.
