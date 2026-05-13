# Sovereign Infrastructure Auditor 🛡️

A passive, goal-driven security auditing agent built on the **Aden Hive Framework**.

This agent specializes in continuous, non-intrusive evaluation of enterprise and sovereign web infrastructure. It dynamically generates execution graphs to analyze DNS integrity, routing patterns, and potential path traversal vulnerabilities without sending active attack payloads.

## Features

*   **DNS Security Audit:** Leverages the `dns_security_scan` tool to verify cryptographic DNS integrity (DNSSEC) and email spoofing protections (SPF, DMARC).
*   **Routing Pattern Analysis:** Examines exposed administrative endpoints and server configurations to detect missing input sanitization or potential path traversal exposures.
*   **Automated Risk Dashboard:** Compiles all findings into a structured, color-coded HTML report with actionable remediation guidance.

## Built With
*   [Aden Hive Framework](https://github.com/adenhq/hive) - Goal-driven AI agent orchestration.

## How it Works
1.  **Intake:** Accepts a target domain (e.g., `example.com`).
2.  **DNS Audit Node:** Executes the specialized DNS tool to pull all relevant records.
3.  **Routing Audit Node:** Checks HTTP headers and tech stack footprints. Runs custom `path_traversal_audit` to simulate hardening checks.
4.  **Reporting Node:** Analyzes the raw JSON data from all nodes and structures an executive summary.

## Setup & Usage
1. Ensure the Aden Hive framework is installed and configured in your environment.
2. Load this agent package into your Hive `exports/` directory or run directly via the CLI:
```bash
hive run path/to/sovereign-infra-auditor --input '{"target_domain": "example.com"}'
```
