# Voice Bot Tester - System Architecture

## Project Overview

**Name**: pretty-good-ai-voice-bot-tester
**Scope**: Working prototype quality Python module for automated voice bot testing
**Development Stack**: UV Python with TDD methodology

## High-Level Design

### System Vision

```mermaid
graph TB
    A[Test Orchestrator] --> B[Call Manager]
    A --> C[AI Agent]
    B --> D[Twilio Client]
    D --> E[Target Voice Bot]
    E --> F[Transcription Service]
    F --> C
    C --> G[Response Generator]
    G --> D
    C --> H[Test Reporter]
```

### Core Components

#### 1. Call Manager

**Responsibility**: Manages Twilio call lifecycle

- Initiates outbound calls to target voice bots
- Monitors call status and duration
- Handles call events and webhooks
- Manages call termination

#### 2. Transcription Service

**Responsibility**: Converts voice to text

- Receives audio streams from Twilio
- Transcribes voice bot responses to text
- Provides real-time transcription updates
- Handles transcription errors and retries

#### 3. AI Agent

**Responsibility**: Autonomous conversation handling

- Processes transcribed bot responses
- Makes decisions based on conversation context
- Determines appropriate responses
- Maintains conversation state
- Detects conversation endpoints

#### 4. Response Generator

**Responsibility**: Generates voice responses

- Converts AI agent decisions to voice
- Sends audio back to Twilio
- Handles TTS options and voice parameters

#### 5. Test Orchestrator

**Responsibility**: Manages test execution

- Defines test scenarios
- Coordinates component interactions
- Handles test lifecycle
- Manages test state

#### 6. Test Reporter

**Responsibility**: Captures and reports results

- Logs conversation transcripts
- Records test outcomes
- Generates test reports
- Tracks success/failure metrics

## System Flows

### Primary Flow: Autonomous Test Execution

```mermaid
sequenceDiagram
    participant TO as Test Orchestrator
    participant CM as Call Manager
    participant TC as Twilio Client
    participant VB as Voice Bot
    participant TS as Transcription
    participant AI as AI Agent
    participant RG as Response Generator
    participant TR as Test Reporter

    TO->>CM: initiate_test(phone_number, scenario)
    CM->>TC: create_call(phone_number)
    TC->>VB: establish_connection()
    VB->>TC: audio_stream(greeting)
    TC->>TS: transcribe(audio)
    TS->>AI: process_response(text)
    AI->>RG: generate_response(decision)
    RG->>TC: send_audio(response)
    TC->>VB: audio_stream(response)

    loop Conversation Turns
        VB->>TC: audio_stream(reply)
        TC->>TS: transcribe(audio)
        TS->>AI: process_response(text)
        AI->>RG: generate_response(decision)
        RG->>TC: send_audio(response)
        TC->>VB: audio_stream(response)
    end

    AI->>CM: end_conversation()
    CM->>TC: hangup()
    CM->>TR: log_results(transcript, outcome)
    TR->>TO: test_completed(report)
```

## Module Design

### Project Structure

```
voice-bot-tester/
├── pyproject.toml           # UV project configuration
├── uv.lock                  # UV lock file
├── README.md
├── .python-version          # Python version specification
├── src/
│   └── voice_bot_tester/
│       ├── __init__.py
│       ├── core/
│       │   ├── __init__.py
│       │   ├── call_manager.py
│       │   ├── transcription.py
│       │   └── response_generator.py
│       ├── ai/
│       │   ├── __init__.py
│       │   ├── agent.py
│       │   └── conversation_state.py
│       ├── orchestration/
│       │   ├── __init__.py
│       │   ├── test_orchestrator.py
│       │   └── scenario.py
│       ├── reporting/
│       │   ├── __init__.py
│       │   ├── reporter.py
│       │   └── transcript.py
│       ├── config/
│       │   ├── __init__.py
│       │   └── settings.py
│       └── utils/
│           ├── __init__.py
│           └── exceptions.py
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── test_call_manager.py
│   │   ├── test_transcription.py
│   │   ├── test_ai_agent.py
│   │   └── test_response_generator.py
│   ├── integration/
│   │   ├── test_call_flow.py
│   │   └── test_end_to_end.py
│   └── fixtures/
│       └── mock_responses.py
└── examples/
    ├── simple_test.py
    └── complex_scenario.py
```

### Core Module Interfaces

#### CallManager

**Purpose**: Manages Twilio call lifecycle

**Key Interfaces**:

- `initiate_call(phone_number: str, config: CallConfig) -> CallSession`
- `monitor_call(call_id: str) -> CallStatus`
- `handle_webhook(event: TwilioEvent) -> None`
- `terminate_call(call_id: str) -> None`

**Dependencies**:

- Twilio SDK
- Configuration settings

#### TranscriptionService

**Purpose**: Converts audio to text

**Key Interfaces**:

- `transcribe_stream(audio_stream: AudioStream) -> AsyncIterator[str]`
- `transcribe_recording(recording_url: str) -> str`
- `set_language(language_code: str) -> None`

**Dependencies**:

- Twilio Transcription API or alternative service
- Audio processing libraries

#### AIAgent

**Purpose**: Autonomous conversation handling

**Key Interfaces**:

- `process_bot_response(text: str, context: ConversationContext) -> AgentDecision`
- `should_end_conversation(context: ConversationContext) -> bool`
- `get_conversation_summary() -> ConversationSummary`

**Dependencies**:

- LLM API via configurable endpoint (provider-agnostic)
- Conversation state management

**Configuration**:

- Custom API endpoint URL
- Custom API key
- Model selection
- Request/response format adapters

#### ResponseGenerator

**Purpose**: Generates voice responses

**Key Interfaces**:

- `generate_speech(text: str, config: VoiceConfig) -> AudioData`
- `stream_to_call(audio: AudioData, call_id: str) -> None`

**Dependencies**:

- TTS service (Twilio, ElevenLabs, etc.)
- Audio format conversion

#### TestOrchestrator

**Purpose**: Manages test execution

**Key Interfaces**:

- `run_test(scenario: TestScenario) -> TestResult`
- `run_test_suite(scenarios: List[TestScenario]) -> TestSuiteResult`
- `register_scenario(scenario: TestScenario) -> None`

**Dependencies**:

- All core components
- Test scenario definitions

#### TestReporter

**Purpose**: Captures and reports results

**Key Interfaces**:

- `log_conversation_turn(turn: ConversationTurn) -> None`
- `generate_report(test_result: TestResult) -> Report`
- `export_transcript(call_id: str, format: str) -> str`

**Dependencies**:

- File system or database
- Report formatting libraries

## Technology Stack

### Core Dependencies

- **Python**: 3.11+
- **Package Manager**: UV
- **Twilio SDK**: `twilio>=9.0.0` - Call management and telephony
- **LLM Integration**: Provider-agnostic via configurable API endpoint
- **HTTP Client**: `httpx>=0.27.0` - Async HTTP requests for LLM API calls
- **Configuration**: `pydantic>=2.0.0` and `pydantic-settings>=2.0.0` - Settings management
- **Logging**: `structlog>=24.0.0` - Structured logging

### Testing Dependencies

- **Test Framework**: `pytest>=8.0.0`
- **Async Testing**: `pytest-asyncio>=0.23.0`
- **Mocking**: `pytest-mock>=3.12.0`
- **Coverage**: `pytest-cov>=4.1.0`
- **HTTP Mocking**: `respx>=0.21.0` - Mock HTTP calls

### Development Dependencies

- **Type Checking**: `mypy>=1.8.0`
- **Linting**: `ruff>=0.2.0`
- **Formatting**: `ruff` (replaces black)
- **Pre-commit**: `pre-commit>=3.6.0`

## Development Methodology: TDD

### Test-First Development Cycle

1. **Write Test**: Define expected behavior through tests
2. **Run Test**: Verify test fails (red)
3. **Write Code**: Implement minimum code to pass
4. **Run Test**: Verify test passes (green)
5. **Refactor**: Improve code while keeping tests green
6. **Repeat**: Continue with next feature

### Testing Strategy

#### Unit Tests

- Test individual components in isolation
- Mock external dependencies
- Focus on single responsibility
- Fast execution

#### Integration Tests

- Test component interactions
- Use test doubles for external services
- Verify data flow between modules
- Medium execution time

#### End-to-End Tests

- Test complete user scenarios
- May use real Twilio test numbers
- Verify system behavior
- Slower execution

### Test Coverage Goals

- **Minimum**: 80% overall coverage
- **Target**: 90%+ for core business logic
- **Critical paths**: 100% coverage for call lifecycle and transcription

## Configuration Management

### Environment-Based Configuration

**Development**: Local testing with mock services
**Staging**: Test Twilio account with real calls
**Production**: Production Twilio account with monitoring

### Key Configuration Areas

- Twilio credentials and phone numbers
- LLM API configuration (endpoint, key, model)
- Transcription service settings
- Logging and monitoring configuration
- Test scenario parameters

### Configuration File Structure

Settings managed through Pydantic Settings with environment variable support:

**Twilio Configuration**:

- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_PHONE_NUMBER`

**AI Agent Configuration**:

- `LLM_API_ENDPOINT` - Custom API endpoint URL (e.g., OpenAI, Anthropic, local LLM, etc.)
- `LLM_API_KEY` - API key for authentication
- `LLM_MODEL` - Model identifier
- `LLM_API_FORMAT` - API request/response format (openai, anthropic, custom)
- `LLM_TIMEOUT` - Request timeout in seconds
- `LLM_MAX_RETRIES` - Maximum retry attempts

**Transcription Configuration**:

- `TRANSCRIPTION_SERVICE`

## Security Considerations

### Credential Management

- Never commit credentials to repository
- Use environment variables or secret management
- Rotate credentials regularly

### Data Privacy

- Handle transcripts as sensitive data
- Implement data retention policies
- Provide transcript deletion capabilities

### API Security

- Validate Twilio webhook signatures
- Implement rate limiting
- Use HTTPS for all external communications

## Deployment Strategy

### Local Development

- Run tests with UV: `uv run pytest`
- Use mock services for Twilio and LLM
- Fast iteration cycle

### CI/CD Pipeline

- Automated testing on push
- Type checking and linting
- Coverage reporting
- Security scanning

### Production Deployment

- Containerized deployment option
- Environment-based configuration
- Monitoring and alerting
- Log aggregation

## Extensibility Points

### Plugin Architecture

- Custom transcription services
- Alternative LLM providers via API endpoint configuration
- Custom API format adapters for LLM providers
- Custom test scenario types
- Report formatters

### LLM Provider Flexibility

The AI Agent is designed to work with any LLM service that provides a compatible API:

**Supported Through Configuration**:

- OpenAI-compatible APIs (OpenAI, LocalAI, Ollama with OpenAI compatibility)
- Anthropic Claude API
- Custom LLM endpoints with adapter pattern
- Local LLM servers

**Adapter Pattern**:
An adapter layer translates between the generic AIAgent interface and provider-specific API formats. This allows adding new providers without modifying core agent logic.

### Future Enhancements

- Web UI for test management
- Real-time test monitoring dashboard
- Advanced conversation analytics
- Multi-language support
- Voice fingerprinting for bot identification

## Success Metrics

### Functional Metrics

- Successful call initiation rate
- Transcription accuracy
- Conversation completion rate
- Test execution time

### Quality Metrics

- Test coverage percentage
- Type safety coverage
- Code complexity scores
- Documentation completeness

### Operational Metrics

- Mean time to detect issues
- False positive rate
- System reliability
- Resource utilization

## Next Steps

1. Set up UV project structure
2. Configure development environment
3. Implement CallManager with TDD
4. Add TranscriptionService with tests
5. Develop AI Agent with conversation logic
6. Integrate ResponseGenerator
7. Build TestOrchestrator
8. Add TestReporter functionality
9. Create example test scenarios
10. Document usage and API
