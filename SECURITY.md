# Security Policy

## Local-First Memory Protection

PolyOffice Second Brain runs locally over MCP stdio with zero external telemetry:

- **Credential Leak Guard (`data_guard`):** Blocks common secret patterns (API keys, bearer tokens, private keys, password assignments) from being stored in vault notes.
- **Strict Scope Isolation:** Global notes and project-scoped notes are separated cleanly so project-specific context does not leak across unrelated repositories.
- **No Network Listeners:** Communicates strictly over local MCP stdio (`stdin`/`stdout`) and writes standard Markdown + local SQLite FTS5 index files inside the configured vault directory.

## Reporting a Vulnerability

If you discover a security issue (path traversal outside the vault, credential guard bypass, SQL injection in FTS5 queries, or unsafe skill/template handling):

1. **Do not open a public GitHub issue** with exploit payloads.
2. Report it privately via GitHub's **Security → Advisories → Report a vulnerability** page on this repository, or contact the maintainer directly.
3. Include reproduction steps and affected files so a fix and regression test can be shipped promptly.
