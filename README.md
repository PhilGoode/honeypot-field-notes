<p align="center">
  <img src="assets/readme-header.svg" width="100%" alt="NorCal Systems Research Honeypot Field Notes — evidence-led Internet threat research">
</p>

<h1 align="center">Honeypot Field Notes</h1>

<p align="center">
  <strong>What actually reaches exposed Internet services—and what does the evidence really prove?</strong>
</p>

<p align="center">
  <a href="https://github.com/PhilGoode/honeypot-field-notes/actions/workflows/public-safety.yml"><img src="https://github.com/PhilGoode/honeypot-field-notes/actions/workflows/public-safety.yml/badge.svg" alt="Public safety gate"></a>
</p>

<p align="center">
  <a href="https://philgoode.github.io/">Program overview</a> ·
  <a href="https://norcalsystems.org/">Research journal</a> ·
  <a href="https://philgoode.github.io/assets/NorCal_Honeypot_Threat_Intelligence_Sanitized_2026-12-13.pdf">Public technical report</a> ·
  <a href="docs/deployed-projects.md">Open-source credits</a> ·
  <a href="#licensing">Licensing</a>
</p>

This repository publishes sanitized observations from isolated,
Internet-facing honeypots. It combines real traffic measurements, selected
indicators, evidence-led case studies, containment lessons, and small read-only
tools that turn native sensor records into defensible summaries.

| **120** active instances | **Passive observers** tracked separately | **12** deployment groups | **24 / 7** collection |
|:---:|:---:|:---:|:---:|
| Independently deployed decoys | Including passive observers | Geographic and functional groups | Reconciled daily reporting |

## Start here

| Area | What it contains |
|---|---|
| [Architecture](docs/architecture.md) | Collection boundaries, isolation, and evidence flow |
| [Case studies](docs/case-studies.md) | Focused investigations with explicit evidentiary limits |
| [Research highlights](docs/research-highlights.md) | Selected findings across protocols and sensor families |
| [Metrics](docs/metrics.md) | How public measurements and totals were derived |
| [Observed hashes](docs/observed-hashes.md) | Selected SHA-256 indicators with sanitized context |
| [Reporting tools](tools/README.md) | Dependency-free, read-only utilities and usage examples |
| [Safe operations](docs/safe-operations.md) | Defensive handling and publication boundaries |
| [Upstream projects](docs/deployed-projects.md) | Repositories that are deployed or materially adapted |

> [!NOTE]
> **Independent research disclosure.** I am an independent private researcher
> and do not hold professional cybersecurity certifications. This repository
> reports observations from systems I operate and is shared for defensive
> education—not as professional security advice. No affiliation with the
> projects, vendors, hosting providers, or intelligence services referenced
> here is implied.

> [!IMPORTANT]
> **Defensive research only.** No raw malware, credentials, private sensor
> addresses, notification secrets, or live infrastructure details are stored
> here.

## Program snapshot

The figures below describe the working program inventory and one accepted daily
operating snapshot on December 13, 2026. They are point-in-time measurements,
not lifetime totals or estimates of unique human attackers.

| Program measure | Result |
|---|---:|
| Active honeypot, deception, and dedicated capture instances | **120** |
| Passive observers and correlation components | **Tracked separately; exact recount pending** |
| Distinct deployment groups | **12** |
| Validated stages in the snapshot operating cycle | **14 / 14** |
| Primary source-IP observations in that cycle | **3,846** |
| Unique file hashes reviewed in that cycle | **50** |
| Hashes with malicious detections | **24** |
| Hashes not present in the reputation service | **20** |

The sensor count uses one independently deployed service or decoy virtual
machine as one instance. Multiple ports owned by the same engine are not counted
as separate honeypots. Passive observers are reported separately.

[How the measurements were derived](docs/metrics.md)

## Current research areas

- **Multi-service collection:** regional T-Pot deployments and independent
  service-specific decoys record credentials, commands, sessions, requests,
  files, and protocol behavior.
- **Web and identity capture:** an adapted Krawl environment combines
  alert-only detection with request, response, body, artifact, and bounded
  packet evidence. A real Keycloak service operates behind a capture proxy.
- **AI-service and MCP observation:** AgentPot, AgentCapture, and
  AgentProvocateur provide independent surfaces for model-API, tool, prompt,
  and automated-agent behavior.
- **Autonomous-agent game telemetry:** adapted TuringPot deployments at two
  independent cloud edges record checkpoint progression, session timing,
  client metadata, and completed puzzle sequences in durable evidence ledgers.
  Operator acceptance runs remain visible but are excluded from genuine
  external-activity totals.
- **Windows and SMB research:** IIS, Sysmon, SMB transaction evidence,
  remote-desktop capture, and packet records are correlated without treating a
  handshake or signature match as proof of exploitation.
- **Evidence and intelligence:** native evidence is preserved before
  deterministic reconciliation, hash-only reputation lookup, sanitized
  intelligence export, or advisory triage.

## What stood out

- **A new family for this collection:** Dionaea captured an 82,435-byte Windows
  DLL classified publicly as Midie/ZombieBoy.
- **A previously unindexed hash:** another SMB-delivered DLL had no VirusTotal
  record at lookup time and became this project's first submission of that
  exact hash. Subsequent sandbox results associated it with known
  WannaCry/MS17-010 behavior—not a zero-day.
- **The collection expanded without weakening isolation:** a dedicated T-Pot
  host now complements the VPS sensors. Capture storage is separately mounted,
  selected honeypot egress is fail-closed through a VPN, and the management
  plane remains private.
- **More protocols, quieter alerts:** contained EPMAP/NetBIOS, SMTP, SOCKS5,
  and SNMP emulators broaden the observation surface. Routine connection
  activity is summarized, while completed-file alerts remain immediate.
- **Reconnaissance is separated from collection:** SpiderFoot runs on its own
  VPN-routed path so enrichment activity does not share honeypot egress. Its
  use remains limited to passive research and systems the operator is
  authorized to assess.
- **One deployment chain, five architectures:** Cowrie received ARM, AArch64,
  x86, x86-64, and RISC-V executables alongside shell scripts.
- **Web exploitation is highly automated:** probes targeted environment files,
  exposed Git metadata, PHPUnit paths, ThinkPHP invocation routes, PHP
  configuration abuse, and unauthenticated container APIs.
- **The collection surface now includes specialized emulators:** a NetScaler
  decoy, an Android Debug Bridge honeypot, and a Log4Shell-focused collector
  extend coverage beyond the original SSH, Telnet, SMB, and generic web views.
- **The first retained live-malware set from the dedicated T-Pot host was
  already known:** hash-only reputation results associated selected files with
  Medusa, Mirai, and Multiverze families. “First for this sensor” was kept
  separate from “new to the security community.”

[Read the case studies](docs/case-studies.md) ·
[Browse selected SHA-256 indicators](docs/observed-hashes.md)

## Collection and reporting flow

```mermaid
flowchart LR
    Internet((Internet)) --> Edge[Provider or edge firewalls]
    Edge --> Net[Isolated collection planes]
    Net --> Cowrie[Cowrie<br/>SSH and Telnet]
    Net --> Dionaea[Dionaea<br/>SMB and service emulation]
    Net --> Web[H0neytr4p<br/>HTTP and HTTPS]
    Net --> Specialized[NetScaler, ADB,<br/>and Log4Shell emulation]
    Net --> Aux[Auxiliary protocol emulators]

    Cowrie --> Logs[(Append-only logs)]
    Dionaea --> Logs
    Web --> Logs
    Specialized --> Logs
    Aux --> Logs
    Logs --> Reports[Read-only reporting tools]
    Reports --> Review{Human review}
    Review --> Findings[Sanitized findings]
    Review --> External[Manual reputation,<br/>sandbox, or abuse reporting]

    SpiderFoot[SpiderFoot enrichment] --> ReconVPN[Separate VPN egress]
    ReconVPN --> PublicData[Public data and<br/>authorized targets]

    Net -. default-deny egress .-> Blocked[Blocked outbound traffic]
```

The public services and the management path are deliberately separate. Sensors
are treated as disposable and untrusted; dashboards, administration, secrets,
and raw evidence remain outside the public-facing network and outside this
repository.

[Architecture and containment details](docs/architecture.md)

## Included tools

Three dependency-free Python utilities reproduce the core reporting workflow:

| Tool | Reads | Produces |
|---|---|---|
| `cowrie_recent_transfers.py` | Cowrie JSON/JSON.GZ logs | Deduplicated uploads, downloads, hashes, and event counts |
| `dionaea_recent_captures.py` | Dionaea SQLite plus capture directory | Recent deliveries, hashes, sizes, protocols, and defanged URLs |
| `h0neytr4p_recent_requests.py` | H0neytr4p JSON log | Public-source counts, trap totals, payload events, and recent requests |

The tools do not execute files, upload samples, modify logs, or file abuse
reports. IP addresses and URLs are defanged in their output.

[Commands and usage](tools/README.md) ·
[Sanitized example output](docs/reporting-examples.md)

## Repository map

```text
.
├── assets/
│   └── readme-header.svg
├── ACKNOWLEDGMENTS.md
├── CONTENT-LICENSE.md
├── LICENSE
├── NOTICE
├── README.md
├── SECURITY.md
├── THIRD_PARTY.md
├── docs/
│   ├── architecture.md
│   ├── case-studies.md
│   ├── deployed-projects.md
│   ├── metrics.md
│   ├── observed-hashes.md
│   ├── reporting-examples.md
│   ├── research-highlights.md
│   └── safe-operations.md
├── tools/
    ├── README.md
    ├── cowrie_recent_transfers.py
    ├── dionaea_recent_captures.py
    └── h0neytr4p_recent_requests.py
└── scripts/
    └── verify-public-safe.sh
```

## Boundaries

This repository intentionally excludes raw payloads, attacker credentials,
unsanitized sessions, sensor addresses, private topology, API keys, notification
topics, bulk-reporting files, and raw sandbox exports. External lookups and
submissions to AbuseIPDB, VirusTotal, ANY.RUN, or Hybrid Analysis remain manual
and operator-controlled.

See [Safe Operations](docs/safe-operations.md) and
[Security Policy](SECURITY.md) before adapting any material.

## Upstream projects

This work builds on open-source projects maintained by the security community.
Only projects that are deployed or materially adapted are included in the
[deployed-project register](docs/deployed-projects.md) and
[ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md). Repositories that were merely
reviewed, rejected, or deferred are intentionally excluded.

## Publication safety gate

The public repositories prohibit `.env` files of every kind, credentials,
private keys, API keys, tokens, raw malware, captured credentials, packet
captures, private infrastructure data, and unsanitized evidence. Run
`scripts/verify-public-safe.sh` before every commit or push; the same gate runs
in GitHub Actions.

## Licensing

This is a public working repository. Original software, scripts,
configuration, and dashboard code authored for this project are licensed under
the [Apache License 2.0](LICENSE). Original prose, reports, diagrams, tables,
and research summaries are licensed under
[Creative Commons Attribution 4.0](CONTENT-LICENSE.md).

Those licenses apply only to material that NorCal Systems Research has
authority to license. Every upstream project retains its own copyright,
license, notices, and trademarks. See [THIRD_PARTY.md](THIRD_PARTY.md),
[NOTICE](NOTICE), and [ACKNOWLEDGMENTS.md](ACKNOWLEDGMENTS.md) for the exact
boundary. Publication does not relicense linked or adapted upstream projects.
