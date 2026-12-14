# Deployed and materially adapted projects

This register documents the upstream repositories that directly contribute to
the operating research environment. It is intentionally narrower than a review
ledger: projects that were only evaluated, rejected, archived for reference, or
placed on a future-work list do not appear here.

| Project | Operational contribution | Integration state |
|---|---|---|
| [T-Pot](https://github.com/telekom-security/tpotce) | Multi-service regional honeypot platform | Deployed |
| [Cowrie](https://github.com/cowrie/cowrie) | SSH/Telnet credentials, commands, sessions, and files | Deployed |
| [Dionaea](https://github.com/DinoTools/dionaea) | Service emulation and malware-download capture | Deployed |
| [ADBHoney](https://github.com/huuck/ADBHoney) | Android Debug Bridge deception and payload collection | Deployed |
| [Beelzebub](https://github.com/beelzebub-labs/beelzebub) | Multi-protocol service emulation and artifact capture | Materially adapted |
| [Krawl](https://github.com/BlessedRebuS/Krawl) | Web, identity, AI-service, and exploit-attempt workspace | Materially adapted |
| [AgentPot](https://github.com/leifdavisson/agentpot) | AI-service and MCP protocol observation | Adapted deployment |
| [NemesIIS detection kit](https://github.com/BLuef0x27/nemesiis-detection-kit) | Selected alert-only signatures | Selected components, extended capture |
| [LiveWire honeypot](https://github.com/HelgeSverre/livewire-honeypot) | Request bodies, uploads, and content-addressed retention | Materially adapted |
| [AgentCapture](https://github.com/Tcotl/AgentCapture) | Autonomous-agent deception and prompt/tool evidence | Constrained deployment |
| [AgentProvocateur](https://github.com/HackingLZ/AgentProvocateur) | Multi-protocol AI-agent lure | Constrained deployment |
| [TuringPot](https://github.com/tracebit-com/turingpot) | Autonomous-agent game checkpoints and sequence telemetry at independent cloud edges | Materially adapted, dual deployment |
| [Canarytokens](https://github.com/thinkst/canarytokens) | Controlled tripwires | Deployed |
| [OpenCanary](https://github.com/thinkst/opencanary) | Lightweight service deception | Deployed |
| [PyRDP](https://github.com/GoSecure/pyrdp) | Remote-desktop session capture | Isolated deployment |
| [OpenCTI](https://github.com/OpenCTI-Platform/opencti) | Sanitized threat-intelligence organization | Private pilot |
| [Keycloak](https://github.com/keycloak/keycloak) | Identity-service behavior behind a capture proxy | Capture-backed deployment |

## Adaptation boundary

Local operational forks remain private because they contain production-specific
behavior, exact trust boundaries, fingerprints, and defensive implementation
details. Any future public community edition will be separately sanitized and
will preserve upstream history, copyright notices, and license obligations.

The repository's Apache 2.0 license covers only original software and
modifications that NorCal Systems Research has authority to license. It does
not replace an upstream project's license. See
[THIRD_PARTY.md](../THIRD_PARTY.md) for the project-by-project boundary.

Public release candidates must remove production addresses, routes, hostnames,
credentials, secret-store references, private management bindings, and details
that would materially assist evasion. They must also ship with safe defaults:
private management, bounded storage, reduced privileges, no automatic execution,
and controlled egress.
