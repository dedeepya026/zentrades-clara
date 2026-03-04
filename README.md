# Clara Agent Automation Pipeline

## Overview

This project implements a **zero-cost automation pipeline** that converts customer conversations into a **deployable AI voice agent configuration** for Clara Answers.

The system processes **demo call transcripts** and **onboarding call transcripts** to automatically generate:

* Structured **Account Memo JSON**
* **Retell Agent Draft Specification**
* Versioned updates (**v1 → v2**)
* **Changelog of configuration changes**

The goal is to simulate Clara’s real onboarding workflow:

```
Client Conversation
        ↓
Operational Rule Extraction
        ↓
Structured Account Configuration
        ↓
AI Voice Agent Prompt
        ↓
Production Agent Spec
```

The pipeline is designed to be:

* Fully **zero-cost**
* **Automated**
* **Version-controlled**
* **Reproducible**

---

# Architecture

The project consists of two pipelines.

## Pipeline A — Demo Call → Preliminary Agent (v1)

```
Demo Transcript
      ↓
Extraction Script
      ↓
Account Memo JSON (v1)
      ↓
Prompt Generator
      ↓
Retell Agent Spec (v1)
      ↓
Stored in Outputs Folder
```

---

## Pipeline B — Onboarding → Agent Update (v2)

```
Onboarding Transcript
        ↓
Update Extraction
        ↓
Patch Existing Memo
        ↓
Generate Updated Agent
        ↓
Create Changelog
        ↓
Store v2 Output
```

---

# Project Structure

```
clara-agent-automation/

README.md
requirements.txt

data/
  demo_calls/
    bens_electric_demo.txt
  onboarding_calls/
    bens_electric_onboarding.txt

scripts/
  extract_demo.py
  extract_onboarding.py
  prompt_generator.py
  generate_diff.py
  batch_process_demo.py
  batch_process_onboarding.py
  utils.py

templates/
  agent_prompt_template.txt

outputs/
  accounts/
    bens-electric/
      v1/
        account_memo.json
        agent_spec.json
      v2/
        account_memo.json
        agent_spec.json

changelog/
  bens-electric_changes.md
```

---

# Installation

### 1. Clone the repository

```
git clone https://github.com/yourusername/clara-agent-automation.git
cd clara-agent-automation
```

---

### 2. Install dependencies

```
pip install -r requirements.txt
```

Dependencies:

```
deepdiff
jinja2
python-slugify
```

---

# Dataset

The pipeline expects transcripts placed in:

```
data/demo_calls/
data/onboarding_calls/
```

Example files:

```
data/demo_calls/bens_electric_demo.txt
data/onboarding_calls/bens_electric_onboarding.txt
```

Demo transcripts generate **v1 configuration**.

Onboarding transcripts generate **v2 updates**.

---

# Running the Pipeline

## Generate v1 (Demo Pipeline)

Run:

```
python scripts/batch_process_demo.py
```

This will:

1. Parse the demo transcript
2. Extract operational details
3. Generate `account_memo.json`
4. Generate `agent_spec.json`

Output:

```
outputs/accounts/<account_id>/v1/
```

---

## Generate v2 (Onboarding Update)

Run:

```
python scripts/batch_process_onboarding.py
```

This will:

1. Read onboarding transcript
2. Update the account memo
3. Generate updated agent spec
4. Generate changelog

Output:

```
outputs/accounts/<account_id>/v2/
```

---

# Output Files

Each account produces the following artifacts.

### Account Memo JSON

Contains structured operational information.

Example:

```
account_id
company_name
business_hours
services_supported
emergency_definition
routing_rules
integration_constraints
questions_or_unknowns
```

---

### Retell Agent Draft Spec

Defines the AI voice agent configuration.

Includes:

```
agent_name
voice_style
system_prompt
call_transfer_protocol
fallback_protocol
variables
version
```

---

### Changelog

Tracks differences between v1 and v2.

Example:

```
business_hours added
timezone defined
emergency routing configured
transfer timeout defined
```

---

# Prompt Design

The generated agent prompt includes:

## Business Hours Flow

* Greeting
* Ask caller purpose
* Collect name and phone
* Determine emergency
* Route or transfer call
* Fallback if transfer fails
* Ask if anything else
* Close call

---

## After Hours Flow

* Greeting
* Ask purpose
* Confirm emergency

If emergency:

* Collect name
* Collect phone
* Collect address
* Attempt transfer

If transfer fails:

* Apologize
* Assure follow-up

If non-emergency:

* Collect request
* Confirm follow-up next business day

---

# Handling Missing Data

The pipeline **does not invent missing information**.

Unknown fields are stored in:

```
questions_or_unknowns
```

Example:

```
business hours not specified
timezone unknown
service area not mentioned
```

This ensures safe automation and avoids hallucination.

---

# Key Design Principles

### Versioning

```
v1 → demo call configuration
v2 → onboarding updated configuration
```

All changes are logged.

---

### Idempotent Automation

Running the pipeline multiple times:

```
does not overwrite existing data
does not create duplicates
```

---

### Zero-Cost Constraint

The solution uses:

* Python scripts
* Local JSON storage
* Free libraries

No paid APIs or services are required.

---

# Known Limitations

* Rule-based extraction instead of full NLP parsing
* CRM integration mocked (Jobber integration simulated)
* Scheduling logic simplified

---

# Possible Improvements

With production access the system could include:

* Local LLM extraction
* Real CRM integrations
* Live Retell agent deployment
* Automatic transcript generation from audio
* Dashboard for agent analytics

---

# Example Output

```
outputs/accounts/bens-electric/

v1/
  account_memo.json
  agent_spec.json

v2/
  account_memo.json
  agent_spec.json

changelog/
  bens-electric_changes.md
```

---

# Summary

This project demonstrates a **structured automation workflow** that converts real client conversations into **deployable AI voice agent configurations**.

The pipeline ensures:

* Safe handling of missing information
* Structured operational configuration
* Version-controlled agent specifications
* Repeatable and scalable automation.

---
