# AI Engineering Framework

**0.1.0 unreleased candidate** — offline-validated, not production-certified. Canonical library of 119 engineering skills, 10 Claude Code specialists and 8 opt-in installation profiles. No paid resources or external plugins are created automatically.

## Quick start

Requirements: Python 3.9+ and a supported coding agent. Claude runtime compatibility has not been smoke-tested. Review the plugin and guard before enabling it.

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 scripts/route.py "Fix ASP.NET Core EF Core N+1" --profile dotnet
python3 scripts/install.py install /path/to/project --profile dotnet
# Restart the agent in the project; inspect skills and rules.
python3 scripts/install.py uninstall /path/to/project
```

Windows: `python scripts/install.py install C:\path\to\project --profile dotnet` or `./scripts/install.ps1 install C:\path\to\project --profile dotnet`. Linux/macOS: `./scripts/install.sh install /path/to/project --profile dotnet`.

The project installer copies selected canonical skills, all specialist agent definitions, and path rules into `.claude/`. It refuses collisions, never overwrites `CLAUDE.md` or settings, and refuses to uninstall modified files. It does not enable hooks or third-party plugins. The optional full plugin is a separate installation mode; don't combine both modes in one project. For local Claude plugin testing use `claude --plugin-dir /absolute/path/to/ai-engineering-framework/plugins/engineering-core` after reviewing the guard. See [Claude plugin docs](https://code.claude.com/docs/en/plugins). The full plugin exposes all skills and therefore costs more metadata context than selected profiles. The router script is advisory; the agent confirms the smallest relevant set. Run it from the framework checkout, not the target project. External plugin entries are recommendations only.

## Profiles

| Profile | Selected domain coverage | Optional tools (not installed) |
|---|---|---|
| minimal | Architecture | local search and tests |
| dotnet | Architecture, .NET, data | C# LSP |
| react | Architecture, frontend | TypeScript LSP |
| python-ml | Architecture, Python/ML, data | Pyright LSP |
| gcp | Architecture, GCP | existing authorized cloud CLI |
| fullstack | All | relevant LSPs |
| security-review | Architecture, security/release | reviewed scanners |
| release-engineering | Architecture, security/release, GCP | existing CI |

All profiles include four common security, testing, release and token skills. Use profiles as a starting point rather than loading every body. See `registry/plugin-registry.json` for candidate tools; verify source, revision, license, dependencies and permission scopes before installation.

## Example workflows

- .NET: route an EF Core N+1 issue, inspect SQL and counts, project DTOs, test relational behavior, compare query count and p95.
- React: route unnecessary rerender; profile production build, remove redundant state/effects, test interaction and compare timing. Use micro-frontends only for independent deployment needs.
- Python ML: route leakage and model training; split by time/group, fit preprocessing on train only, compare simple baseline, record held-out results and data hash.
- GCP: route workload and cost constraints; compare Cloud Run/GKE/Compute Engine, document quotas, IAM, costs, failure recovery; do not provision without approval.

## Structure

`plugins/engineering-core/{skills,agents,hooks,scripts}` — canonical library and optional hook. `profiles/` — selected domains. `registry/` — routing, sources and plugin candidates. `scripts/` — install, route, validate, compare benchmarks, release gate. `tests/` — offline test suite and scenario catalog. `templates/` — discovery, ADR, HLD, contract and review formats. `adapters/` — portability guidance. `reports/` — actual results and blockers.

## Verification and release

`python scripts/evaluate.py --evidence PATH` checks the declared rubric and evidence references for the current content hash; it cannot establish the authenticity of independent reviews or logs. Human/independent verification of evidence is mandatory. Without a full evidence bundle the command exits 1. Do not publish until all required gates and final holdout pass with score >95. `scripts/benchmark.py` compares paired recorded all-agent usage; no measured provider data is included. The 30% token reduction is a target only.

See `reports/REPORT.md` for actual results and outstanding work. The provided CI workflow is unexecuted on hosted runners. Windows and macOS are supported by design, not verified here. The MIT license is a proposed default for original framework code, subject to owner review.
