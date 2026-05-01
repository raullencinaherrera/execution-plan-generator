# AI Execution Plan Generator

The AI Execution Plan Generator is the planning layer of the AI-driven operations architecture.

It transforms high-level AI decisions into structured, validated execution plans that can be safely interpreted by execution systems such as Rundeck.

The goal is to introduce a controlled intermediate layer between AI reasoning and real-world automation.

---

## Core Idea

AI should not generate infrastructure automation directly.

Instead:

AI Decision → Execution Plan → Execution Layer → Controlled Execution

This ensures that:

* AI outputs intent, not automation
* Execution plans are structured and validated
* Automation remains predictable and governed
* Systems can support multiple orchestration backends

---

## How It Works

The system receives structured decisions from the AI Operations Engine:

{
"intent": "resolve_authentication_issue",
"recommended_action": "Refresh API token",
"confidence": "high"
}

These are transformed into structured execution plans:

{
"pipeline_id": "resolve_authentication_issue",
"name": "Resolve Authentication Issue",
"requires_approval": true,
"steps": [
{
"order": 1,
"id": "validate_secret_exists",
"type": "script",
"script": "scripts/validate_secret.py"
},
{
"order": 2,
"id": "refresh_token",
"type": "script",
"script": "scripts/refresh_token.py"
}
]
}

This plan is then passed to the execution layer.

---

## Architecture

AI Operations Engine
↓
Execution Plan Generator
↓
Execution Layer (Rundeck, Prefect, etc.)
↓
Automation Execution

---

## Key Components

### 1. Decision Interpreter

Processes AI decisions and extracts:

* intent
* required actions
* execution constraints

---

### 2. Action Catalog

Defines all allowed operations:

* validate_secret_exists
* refresh_token
* retry_failed_flow
* notify_owner

This ensures:

* no arbitrary actions
* controlled execution
* validation of AI output

---

### 3. Execution Plan Builder

Generates structured pipelines:

* ordered steps
* validated scripts
* execution metadata

---

### 4. Validation Layer

Ensures that:

* all actions are supported
* steps are valid and ordered
* unsafe or unknown actions are rejected

---

## Example Flow

Prefect flow fails (401 Unauthorized)
↓
AI Operations Engine detects issue
↓
Decision: resolve_authentication_issue
↓
Execution plan generated
↓
Execution layer consumes the plan

---

## Why This Layer Matters

Without this layer:

AI → directly generates automation

Problems:

* unsafe execution
* unpredictable workflows
* no governance

With this layer:

AI → structured plan → validated → executed

Benefits:

* control
* safety
* auditability
* multi-orchestrator support

---

## Project Structure

generator/      # Decision → execution plan transformation
catalog/        # Action definitions
validators/     # Plan validation logic
examples/       # Sample decisions and plans

---

## Relationship with Other Components

This repository is part of a modular architecture:

AI Operations Engine → Decision layer
AI Execution Plan Generator → Planning layer
Execution Layer (Rundeck) → Execution layer

---

## Current Limitations

* Static action catalog
* No policy engine yet
* Limited validation rules
* No dynamic plan optimization

---

## Roadmap

[ ] Add policy-based validation
[ ] Add dynamic plan optimization
[ ] Add support for multiple execution backends
[ ] Integrate with feedback loop
[ ] Add approval workflows

---

## Positioning

This is not an automation generator.

It is a governed planning system that:

translates AI intent into safe, structured execution plans

---

## Status

Prototype focused on demonstrating controlled transformation of AI decisions into execution-ready plans.
