# GNSS Sentinel Lab

[Français](README.md) · [Facilitator guide](workshop/animation.pdf) · [Participant handout](workshop/participants.pdf) · [Test results](tests/reference.csv) · [MIT license](LICENSE)

**What happens when a clock correction makes an old report look newer than the latest one?** This offline workshop explores that question with two civil preparedness exercises, 24 reproducible variations and entirely synthetic data. The interface and workshop materials are in French.

## Run locally

Download the ZIP, extract it and open [docs/index.html](docs/index.html) in a browser with JavaScript enabled. The single HTML file includes the entire application. No server, account, package manager or sensor is required.

1. Choose **Places d’hébergement** and **Retour à l’heure exacte**. A shelter reports 40 places at 12:02. The clock is corrected and the next report shows zero at 12:01. A second shelter reports 12. Selecting by timestamp yields 52 places. Using the requested reporting round yields 12.
2. Try **Un centre ne répond pas**. A partial response leaves the total unknown. Then try **Déclaration du centre erronée** to see how both rules can fail.
3. Choose **Demandes d’aide**. With valid supporting evidence for 80% of 1,000 applications, the exercise assigns 792 correctly and holds 208 for review. With incorrect evidence for every case, it misclassifies 55. These counts describe the simulation.

Use **Exporter le bilan** to download a JSON result or **Imprimer sans le corrigé** to print a shelter worksheet. Web deployments provide a shareable scenario link. In local file mode the sharing link stays hidden.

## Scope

The facilitator has already declared the time uncertain. The app does not access a GNSS receiver, detect interference, certify timestamps or operate a real service. No personal data is needed. The exercises cannot establish real availability or entitlement to aid.

The [contributor guide](CONTRIBUTING.md) explains how to rerun the Chromium tests. The [reference CSV](tests/reference.csv) contains 96 combinations of scenarios and viewport sizes, including expected failures of the simulated rules.

Distributed under the [MIT license](LICENSE).
