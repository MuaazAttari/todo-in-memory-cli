<!-- SYNC IMPACT REPORT:
Version change: N/A (initial creation) → 1.0.0
Modified principles: N/A
Added sections: All sections (initial creation)
Removed sections: N/A
Templates requiring updates: ✅ all updated
Follow-up TODOs: None
-->
# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Agentic Development (NON-NEGOTIABLE)
All code must be generated exclusively by Claude Code AI agents; User-written implementation code is strictly prohibited; The user may only review outputs, provide feedback, and approve or reject iterations; Any solution including manually authored code is invalid.

### II. Specification-Driven Development
The project must strictly follow the Agentic Dev Stack workflow in exact order: Specification Writing → Plan Generation → Task Decomposition → Implementation via Claude Code; No phase may begin before the previous phase is completed and reviewable; Each phase must produce concrete, inspectable artifacts.

### III. In-Memory Data Storage (NON-NEGOTIABLE)
All task data must be stored in memory only; The use of files, databases, caching layers, or external storage of any kind is strictly forbidden; Application state must reset on every program restart; Persistence is explicitly out of scope for this phase.

### IV. Console Application Interface
The application must provide a command-line interface for user interaction; All core features must be accessible through console commands; User input and output should follow standard CLI patterns with clear prompts and feedback.

### V. Complete Feature Implementation (NON-NEGOTIABLE)
The Todo application must implement all five core features: Add a task, Delete a task, Update a task, View all tasks, Mark a task as complete; Each feature must be explicitly defined in the specification and traceable from spec → plan → task → code; Partial implementation is not acceptable.

### VI. Clean Code Architecture
Implementation must follow clean, readable, and modular Python code practices; Clear separation of concerns with functions and modules having single, well-defined responsibilities; Meaningful naming conventions; No dead code or unused abstractions; Must follow proper Python project structure, not a single-file script.

## Technology Constraints

The project must only use:
- Python 3.13 or higher
- UV for environment and dependency management
- Claude Code for all implementation
- Spec-Kit Plus for specifications and governance
- The introduction of alternative tools, languages, or frameworks is not permitted.

## Engineering Standards

The implementation must adhere to the following standards:
- Clean, readable, and modular Python code
- Clear separation of concerns
- Functions and modules with single, well-defined responsibilities
- Meaningful naming conventions
- No dead code or unused abstractions
- The project must follow a proper Python project structure, not a single-file script

## Deliverables and Repository Structure

The final GitHub repository must contain all of the following:
- A Constitution file (this document)
- A specs/ directory containing: Versioned specification history, Iteration records
- A /src directory containing all Python source code
- A README.md with: Project overview, Setup instructions, Execution instructions
- A CLAUDE.md file describing: How Claude Code is used, Agent responsibilities, Expected workflows

## Governance

This constitution is the highest authority governing the project; Every phase must be reviewable and auditable; Any deviation from this constitution invalidates the phase output; Compliance is evaluated continuously, not only at completion; The constitution may not be modified retroactively once Phase I has begun; Any changes must be explicit, versioned, and approved before implementation continues.

**Version**: 1.0.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01


