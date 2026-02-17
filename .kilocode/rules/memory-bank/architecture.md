# Architecture

## System Overview

The system is a Python module that automates voice bot testing by placing calls, transcribing responses, and generating replies with an AI agent. It is designed as a modular, extensible architecture with clear component boundaries.

## Core Components

- Call Manager: Initiates and manages Twilio calls and lifecycle events.
- Transcription Service: Converts audio responses to text for downstream processing.
- AI Agent: Interprets transcripts and decides responses using a provider-agnostic LLM API.
- Response Generator: Converts AI agent responses to audio and sends them back into the call.
- Test Orchestrator: Executes test scenarios and coordinates components.
- Test Reporter: Captures transcripts, metrics, and outcomes for reporting.

## Key Design Decisions

- Provider-agnostic LLM integration using configurable API endpoints and keys.
- Settings managed via environment variables with Pydantic validation.
- Async-friendly I/O boundaries to support streaming audio and transcription.
- Test-driven development as the primary implementation approach.

## Source Code Paths

- Core Twilio integration: src/voice_bot_tester/core
- AI agent and providers: src/voice_bot_tester/ai
- Orchestration: src/voice_bot_tester/orchestration
- Reporting: src/voice_bot_tester/reporting
- Configuration: src/voice_bot_tester/config
- Utilities: src/voice_bot_tester/utils
