# Acknowledgments

NorCal Systems Research combines original integration, evidence-preservation,
reporting, and dashboard work with projects maintained by the open-source
security community. The projects below are credited because they are deployed
or materially adapted in the operating research environment. Repositories that
were only reviewed, rejected, or deferred are intentionally excluded.

## Platform and service capture

- [T-Pot](https://github.com/telekom-security/tpotce), maintained by Deutsche
  Telekom Security GmbH, provides the multi-honeypot platform used by the home,
  European, and Asia-Pacific regional collectors.
- [Cowrie](https://github.com/cowrie/cowrie) provides SSH and Telnet interaction
  capture, including credentials, commands, sessions, and file transfers.
- [Dionaea](https://github.com/DinoTools/dionaea) provides network-service and
  malware-download capture, including the SMB evidence discussed in these
  notes.
- [ADBHoney](https://github.com/huuck/ADBHoney) provides Android Debug Bridge
  deception and Android payload collection.
- [Beelzebub](https://github.com/beelzebub-labs/beelzebub) is the foundation of
  an adapted multi-protocol emulator with protected artifact capture and a
  private operations view.
- [OpenCanary](https://github.com/thinkst/opencanary) provides lightweight
  service deception with retained notification evidence.
- [PyRDP](https://github.com/GoSecure/pyrdp) provides isolated remote-desktop
  session capture.

## Web, identity, and exploit-attempt research

- [Krawl](https://github.com/BlessedRebuS/Krawl) is the foundation of the
  adapted web, identity, AI-service, and exploit-attempt analysis workspace.
- [NemesIIS detection kit](https://github.com/BLuef0x27/nemesiis-detection-kit)
  supplied selected alert-only rules that were extended with separate request,
  body, artifact, and packet capture.
- [LiveWire honeypot](https://github.com/HelgeSverre/livewire-honeypot) was
  adapted for bounded web-request bodies, uploaded artifacts,
  content-addressed retention, and analyst review.
- [Keycloak](https://github.com/keycloak/keycloak) provides the real identity
  service placed behind a capture proxy for authentication and token-abuse
  observation.
- [Canarytokens](https://github.com/thinkst/canarytokens) provides controlled
  document, credential, and infrastructure tripwires used in private alerting.

## AI-service and agent observation

- [AgentPot](https://github.com/leifdavisson/agentpot) provides AI-service and
  Model Context Protocol emulation with structured prompt, tool, and session
  telemetry.
- [AgentCapture](https://github.com/Tcotl/AgentCapture) provides a dedicated
  autonomous-agent deception surface used under constrained operating controls.
- [AgentProvocateur](https://github.com/HackingLZ/AgentProvocateur) provides a
  separate multi-protocol AI-agent lure with a private management view.
- [TuringPot](https://github.com/tracebit-com/turingpot), maintained by
  Tracebit, is the foundation of two independently hosted autonomous-agent
  game surfaces. The local adaptation adds durable evidence retention,
  explicit owner-test labeling, and a private comparative dashboard.

## Intelligence organization

- [OpenCTI](https://github.com/OpenCTI-Platform/opencti) provides the private
  threat-intelligence knowledge base that receives sanitized, bounded exports.

Project names and trademarks belong to their respective owners. Inclusion here
does not imply affiliation, sponsorship, endorsement, or responsibility for
NorCal Systems Research. Each project remains governed by its own license,
documentation, and security guidance. The repository's Apache 2.0 and CC BY
4.0 grants apply only to original NorCal Systems Research material. See
[THIRD_PARTY.md](THIRD_PARTY.md) for the redistribution boundary.
