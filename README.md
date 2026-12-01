# AI Supply Chain & Model Provenance Assurance Lab

### Trust the model. Verify the components. Govern the dependencies.

An interactive AI governance and technical assurance laboratory exploring AI model provenance, software supply-chain integrity, third-party vendor risk and dependency vulnerabilities.

**Demonstration institution:** Meridian Financial Group (Fictional)  
**Application:** Streamlit  
**Repository:** [ai-supply-chain-provenance-lab](https://github.com/Shinobi-Weapon-X/ai-supply-chain-provenance-lab)

---

## 1. Project Overview

The AI Supply Chain & Model Provenance Assurance Lab is a portfolio project designed to demonstrate how a financial institution can strengthen governance and oversight of its artificial intelligence supply chain.

As financial institutions increasingly depend on AI models, external technology providers, datasets and software components, understanding where these assets originate and whether they remain trustworthy becomes an important governance responsibility.

This project explores a practical assurance approach through an interactive dashboard developed for the fictional Meridian Financial Group.

The laboratory brings together six complementary governance capabilities:

- AI asset and model registration.
- Third-party vendor assurance.
- Model and dataset provenance.
- Software dependency vulnerability monitoring.
- AI supply-chain incident simulation.
- Board-level assurance reporting.

### Business Case

An AI model cannot be assessed in isolation from the components and services supporting it.

A model may have an approved development history but still introduce risk through an unverified deployment artefact, an expired vendor assurance record, an untracked dataset or a vulnerable software dependency.

The laboratory demonstrates how these risks can be brought into a consolidated governance environment.

**Key business objectives:**

1. Improve visibility of AI assets and their approval status.
2. Establish traceability between approved and deployed model artefacts.
3. Strengthen oversight of external vendors and datasets.
4. Identify dependency risks and potential supply-chain changes.
5. Demonstrate structured responses to simulated AI incidents.
6. Translate technical assurance findings into executive-level governance indicators.

---

## 2. Interactive Dashboard

The application contains six dashboard tabs.

### 01 — AI Asset & Model Registry

Provides an overview of registered AI models, their ownership, versions and governance status.

The registry demonstrates how model approval information can be compared against deployment information to identify inconsistencies.

### 02 — Third-Party Vendor Risk Assessment

Provides synthetic vendor assurance records to demonstrate oversight of external providers.

The dashboard highlights assurance information and identifies expired vendor assurance records requiring governance attention.

### 03 — Model & Dataset Provenance

Demonstrates provenance tracking and artefact integrity verification.

The application uses SHA-256 fingerprints to compare approved and deployed model artefacts and assess whether their contents match.

Dataset provenance records provide an additional demonstration of traceability and governance oversight.

### 04 — Dependency Vulnerability & Change Monitoring

Provides visibility of synthetic software dependency records and associated risk classifications.

The dashboard demonstrates how dependency information can support vulnerability monitoring and change oversight.

### 05 — AI Supply-Chain Incident Simulator

Contains four synthetic incident scenarios.

These scenarios demonstrate how governance teams might assess supply-chain events, identify potential exposure and consider appropriate response recommendations.

The responses are simulated and do not perform actual technical containment.

### 06 — Board Assurance & Risk Dashboard

Consolidates selected technical and governance indicators into an executive-facing view.

The dashboard demonstrates how detailed technical findings can be translated into governance priorities and board-level oversight information.

---

## 3. Technical Assurance & SHA-256 Verification

A central feature of the laboratory is its demonstration of cryptographic artefact integrity verification.

The application uses Python's standard-library `hashlib` functionality to calculate SHA-256 fingerprints from actual synthetic artefact files.

### Verification approach

The demonstration follows this general process:

1. Identify the approved model artefact.
2. Read the artefact contents.
3. Calculate its SHA-256 fingerprint.
4. Identify the deployed model artefact.
5. Calculate its SHA-256 fingerprint.
6. Compare the two fingerprints.
7. Evaluate the version and approval information.
8. Present the resulting governance status.

### Governance outcomes

Models with matching approved and deployed fingerprints, consistent versions and appropriate approval status can pass the demonstration checks.

Models with version or fingerprint discrepancies are placed on HOLD for further review.

This illustrates an important assurance principle:

**A model deployment should not be trusted solely because its name or registration record appears familiar. Its underlying artefact and approval information should also be checked.**

The demonstration is an integrity-checking exercise, not a complete model security assessment or cryptographic supply-chain attestation system.

---

## 4. Synthetic Demonstration Results

The laboratory uses fictional records and synthetic artefacts to demonstrate its governance workflows.

The current demonstration produces the following results:

| Assurance indicator | Demonstration result |
|---|---:|
| Verified models | 2 / 4 |
| Verified datasets | 2 / 4 |
| Critical dependencies | 1 |
| Expired vendor assurance records | 1 |
| Registered model records | 4 |
| Incident simulation scenarios | 4 |

### Model verification findings

Two of the four registered models have matching approved and deployed fingerprints and pass the demonstration checks.

The other two models contain version and fingerprint mismatches and are assigned a HOLD outcome.

### Governance interpretation

These results illustrate how a consolidated assurance dashboard can identify issues that may otherwise remain distributed across model registries, vendor records, datasets and software dependency inventories.

The findings are intended to support discussion about governance controls, investigation priorities and management oversight.

All results are synthetic demonstration outputs and are not independently validated security findings.

---

## 5. Technology Stack

| Technology | Application |
|---|---|
| Python | Application logic and assurance processing |
| Streamlit | Interactive dashboard and user interface |
| Pandas | Data manipulation and analysis |
| Plotly | Interactive data visualisation |
| hashlib | SHA-256 fingerprint calculation |
| JSON | Structured provenance and dependency records |
| GitHub Codespaces | Cloud-based development environment |
| Git & GitHub | Source control and project repository |

### Project Structure

```text
ai-supply-chain-provenance-lab/
│
├── app.py
├── app_backup_v1.py
├── app_backup_v2.py
├── README.md
├── requirements.txt
│
├── assets/
│
├── data/
│   ├── models/
│   ├── model_provenance.json
│   └── sbom.json
│
└── modules/
    ├── provenance.py
    └── README.md
```

The backup application files are retained as development backups and are not required to launch the main application.

---

## 6. Limitations & Disclaimers

This project is an educational AI governance and technical assurance demonstration.

The following limitations apply:

- **Synthetic information:** All institutional records, vendors, models, datasets, dependencies and incident scenarios are fictional or synthetic.
- **Test artefacts:** Model artefacts are small text-based test fixtures, not trained or operational AI models.
- **Limited integrity scope:** SHA-256 fingerprint comparison demonstrates file-content integrity checking but does not establish model safety, authenticity of the original approval process or trusted execution.
- **Synthetic dependency ratings:** Dependency severity classifications have not been independently verified against real-world CVEs or vulnerability databases.
- **Simulated incidents:** Incident scenarios and recommended responses do not execute technical containment, remediation or production security operations.
- **Demonstration assurance:** Dashboard results are not production assurance certifications, independent security audits or evidence of regulatory compliance.

The laboratory should be interpreted as a practical demonstration of governance concepts and assurance workflows rather than a production-ready security platform.

---

## 7. Installation & Deployment

### Prerequisites

- Python environment.
- Git.
- GitHub account (for Codespaces development).
- Access to the project repository.

### Option A — GitHub Codespaces

1. Open the GitHub repository.
2. Select the **Code** button.
3. Select the **Codespaces** tab.
4. Open an existing Codespace or create a new one.
5. Wait for the development environment to initialise.

Open the integrated Terminal and execute:

```bash
pip install -r requirements.txt
```

Launch the application:

```bash
streamlit run app.py
```

Open the forwarded Streamlit port when prompted by Codespaces.

### Option B — Local Installation

Clone the repository:

```bash
git clone https://github.com/Shinobi-Weapon-X/ai-supply-chain-provenance-lab.git
```

Enter the project directory:

```bash
cd ai-supply-chain-provenance-lab
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

### Option C — Streamlit Community Cloud

The application can be prepared for deployment through Streamlit Community Cloud.

1. Ensure the complete project source code is committed to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Sign in using GitHub.
4. Select **Create app**.
5. Choose the project repository and `main` branch.
6. Set the application entry point to `app.py`.
7. Deploy the application.

Deployment requires the repository to contain all required application files and data dependencies.

---

## Project Purpose

This laboratory explores a fundamental principle of responsible AI governance:

**Trust in AI must extend beyond the model itself.**

It must also consider the integrity of the artefacts, the provenance of datasets, the assurance of external providers, the security of software dependencies and the governance of changes throughout the AI supply chain.

By combining technical verification with risk oversight and executive reporting, this project demonstrates how AI governance can connect engineering controls with institutional accountability.

---

*Developed as an independent AI Governance portfolio project.*  
*Demonstration institution: Meridian Financial Group (Fictional).*  
*All records and results are synthetic and intended for educational purposes.*