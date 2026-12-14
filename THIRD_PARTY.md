# Third-party projects and license boundary

NorCal Systems Research uses and adapts open-source security projects. Those
projects are not relicensed by this repository. Their code, documentation,
names, and trademarks remain subject to the copyright notices and licenses in
their own upstream repositories.

This repository currently publishes links, attribution, original research
documentation, and original read-only reporting tools. It does not vendor or
redistribute the source trees of the projects listed below.

| Upstream project | Upstream repository | Relationship |
|---|---|---|
| T-Pot | [telekom-security/tpotce](https://github.com/telekom-security/tpotce) | Deployed platform |
| Cowrie | [cowrie/cowrie](https://github.com/cowrie/cowrie) | Deployed sensor |
| Dionaea | [DinoTools/dionaea](https://github.com/DinoTools/dionaea) | Deployed sensor |
| ADBHoney | [huuck/ADBHoney](https://github.com/huuck/ADBHoney) | Deployed sensor |
| Beelzebub | [beelzebub-labs/beelzebub](https://github.com/beelzebub-labs/beelzebub) | Upstream engine beneath original operations and artifact-workflow additions |
| Krawl | [BlessedRebuS/Krawl](https://github.com/BlessedRebuS/Krawl) | Upstream application beneath original dashboard and capture extensions |
| AgentPot | [leifdavisson/agentpot](https://github.com/leifdavisson/agentpot) | Adapted deployment with original integration and presentation work |
| NemesIIS detection kit | [BLuef0x27/nemesiis-detection-kit](https://github.com/BLuef0x27/nemesiis-detection-kit) | Selected upstream signatures with original capture and dashboard extensions |
| LiveWire honeypot | [HelgeSverre/livewire-honeypot](https://github.com/HelgeSverre/livewire-honeypot) | Upstream collector with original bounded-retention and analyst-view additions |
| AgentCapture | [Tcotl/AgentCapture](https://github.com/Tcotl/AgentCapture) | Constrained deployment |
| AgentProvocateur | [HackingLZ/AgentProvocateur](https://github.com/HackingLZ/AgentProvocateur) | Constrained deployment |
| TuringPot | [tracebit-com/turingpot](https://github.com/tracebit-com/turingpot) | Upstream autonomous-agent game logic beneath original durable-retention, relay, and dashboard work |
| Canarytokens | [thinkst/canarytokens](https://github.com/thinkst/canarytokens) | Deployed tripwire service |
| OpenCanary | [thinkst/opencanary](https://github.com/thinkst/opencanary) | Deployed sensor |
| PyRDP | [GoSecure/pyrdp](https://github.com/GoSecure/pyrdp) | Isolated deployment |
| OpenCTI | [OpenCTI-Platform/opencti](https://github.com/OpenCTI-Platform/opencti) | Private intelligence pilot |
| Keycloak | [keycloak/keycloak](https://github.com/keycloak/keycloak) | Upstream identity service behind original capture and presentation layers |

## Original-work boundary

The Apache License 2.0 in this repository applies only to original software,
scripts, configuration, dashboard code, and modifications for which Phil
Schuyler/NorCal Systems Research has authority to grant that license. Examples
include original Super Beelzebub operations and artifact-workflow components,
EternalBlue Capture Intelligence presentation, Krawl dashboard extensions,
and original integration and evidence-reporting utilities.

It does not replace or override any upstream license. If a future public
release incorporates modified upstream files, that release must retain the
upstream copyright and license notices, identify modifications, include any
required NOTICE material, and satisfy the upstream license before publication.
