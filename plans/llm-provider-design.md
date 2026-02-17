# LLM Provider Abstraction Design

## Overview

The AI Agent component is designed to work with any LLM service through a provider-agnostic architecture. This allows the system to use OpenAI, Anthropic Claude, local LLMs, or any custom endpoint without modifying core agent logic.

## Architecture Pattern: Adapter

The system uses the **Adapter Pattern** to provide a unified interface for different LLM providers while allowing each to maintain its specific API format.

```mermaid
graph TB
    A[AI Agent] --> B[LLM Provider Interface]
    B --> C[OpenAI Adapter]
    B --> D[Anthropic Adapter]
    B --> E[Custom Adapter]
    C --> F[Any OpenAI-compatible endpoint]
    D --> G[Anthropic Claude API]
    E --> H[Custom LLM endpoint]
```

## Core Interfaces

### LLMProvider (Abstract Interface)

**Purpose**: Define the contract that all LLM adapters must implement

**Key Methods**:

- `chat_completion(messages: List[Message], config: CompletionConfig) -> CompletionResponse`
- `stream_completion(messages: List[Message], config: CompletionConfig) -> AsyncIterator[str]`
- `validate_config() -> bool`
- `get_provider_name() -> str`

### Message Format

Standard message format used internally:

```
Message:
  - role: "system" | "user" | "assistant"
  - content: str
  - metadata: Optional[Dict]
```

### CompletionConfig

Configuration for completion requests:

```
CompletionConfig:
  - temperature: float
  - max_tokens: int
  - stop_sequences: Optional[List[str]]
  - top_p: Optional[float]
  - frequency_penalty: Optional[float]
  - presence_penalty: Optional[float]
```

### CompletionResponse

Standard response format:

```
CompletionResponse:
  - content: str
  - model: str
  - usage: TokenUsage
  - finish_reason: str
  - provider: str
```

## Adapter Implementations

### OpenAIAdapter

**Supports**:

- OpenAI API (GPT-4, GPT-3.5, etc.)
- Any OpenAI-compatible endpoint (LocalAI, Ollama with OpenAI mode, etc.)

**Configuration**:

- `endpoint`: API base URL (default: <https://api.openai.com/v1>)
- `api_key`: Authentication key
- `model`: Model identifier
- `organization`: Optional organization ID

**Request Format**:
Follows OpenAI Chat Completion API format with messages array and parameters.

**Response Handling**:
Parses OpenAI response format and maps to CompletionResponse.

### AnthropicAdapter

**Supports**:

- Anthropic Claude API (Claude 3, Claude 2, etc.)

**Configuration**:

- `endpoint`: API base URL (default: <https://api.anthropic.com/v1>)
- `api_key`: Authentication key (x-api-key header)
- `model`: Model identifier
- `anthropic_version`: API version header

**Request Format**:
Follows Anthropic Messages API format with specific parameter names.

**Response Handling**:
Parses Anthropic response format and maps to CompletionResponse.

### CustomAdapter

**Supports**:

- Any custom LLM endpoint with user-defined format

**Configuration**:

- `endpoint`: Custom API URL
- `api_key`: Authentication key
- `model`: Model identifier
- `request_template`: Jinja2 template for request body
- `response_parser`: JSON path or custom function for response parsing
- `headers`: Additional HTTP headers

**Flexibility**:
Allows users to define their own request/response mappings for proprietary or non-standard LLM APIs.

## Adapter Registry

**Purpose**: Manage available adapters and select the appropriate one based on configuration

**Key Features**:

- Register built-in adapters (OpenAI, Anthropic)
- Register custom adapters at runtime
- Select adapter based on configuration
- Validate adapter compatibility

**Usage Pattern**:

```
registry = LLMAdapterRegistry()
registry.register("openai", OpenAIAdapter)
registry.register("anthropic", AnthropicAdapter)

adapter = registry.get_adapter(provider_type="openai", config=settings)
```

## Configuration System

### Environment Variables

**Generic LLM Configuration**:

- `LLM_PROVIDER` - Provider type (openai, anthropic, custom)
- `LLM_API_ENDPOINT` - Full API endpoint URL
- `LLM_API_KEY` - Authentication key
- `LLM_MODEL` - Model identifier

**OpenAI-Specific** (optional):

- `LLM_OPENAI_ORGANIZATION` - Organization ID

**Anthropic-Specific** (optional):

- `LLM_ANTHROPIC_VERSION` - API version (default: 2023-06-01)

**Custom Provider** (optional):

- `LLM_CUSTOM_REQUEST_TEMPLATE` - Request body template
- `LLM_CUSTOM_RESPONSE_PATH` - JSON path to response content
- `LLM_CUSTOM_HEADERS` - Additional headers as JSON

### Settings Model

Pydantic model for LLM configuration:

**LLMSettings**:

- `provider`: Provider type
- `api_endpoint`: API URL
- `api_key`: Authentication key
- `model`: Model identifier
- `timeout`: Request timeout (default: 30s)
- `max_retries`: Maximum retry attempts (default: 3)
- `temperature`: Default temperature (default: 0.7)
- `max_tokens`: Default max tokens (default: 1000)
- `provider_specific`: Dict for provider-specific settings

## HTTP Client Configuration

### Using httpx

All adapters use `httpx.AsyncClient` for HTTP requests:

**Features**:

- Async/await support
- Connection pooling
- Automatic retries
- Timeout configuration
- Custom headers
- Request/response logging

### Error Handling

**Common Errors**:

- HTTP 401: Invalid API key
- HTTP 429: Rate limit exceeded
- HTTP 500: Provider server error
- Timeout: Request timeout
- Connection: Network failure

**Retry Strategy**:

- Exponential backoff for rate limits
- Retry on 5xx errors
- No retry on 4xx errors (except 429)
- Maximum 3 retries by default

## Testing Strategy

### Unit Tests

**Adapter Tests**:

- Test request format generation
- Test response parsing
- Test error handling
- Test configuration validation
- Mock HTTP responses

**Registry Tests**:

- Test adapter registration
- Test adapter selection
- Test fallback behavior

### Integration Tests

**Real API Tests** (optional, with rate limiting):

- Test OpenAI adapter with real API
- Test Anthropic adapter with real API
- Test streaming responses
- Test error recovery

### Mock Fixtures

**Mock LLM Responses**:

- Standard completion responses
- Error responses (rate limit, invalid key)
- Streaming response chunks
- Edge cases (empty response, malformed JSON)

## Security Considerations

### API Key Management

- Never log API keys
- Store keys in environment variables
- Support key rotation
- Encrypt keys at rest if persisting

### Request Validation

- Validate all configuration before requests
- Sanitize user input in prompts
- Implement request size limits
- Monitor token usage

### Rate Limiting

- Implement client-side rate limiting
- Respect provider rate limits
- Add backoff for rate limit errors
- Log rate limit hits

## Performance Optimization

### Connection Pooling

- Reuse HTTP connections
- Configure pool size based on concurrency
- Set appropriate timeouts

### Caching

- Cache model metadata
- Cache repeated prompts (optional)
- Cache provider capabilities

### Token Management

- Track token usage per request
- Implement token budgets
- Optimize prompt length
- Warn on high token usage

## Extensibility

### Adding New Providers

To add a new LLM provider:

1. Create adapter class implementing `LLMProvider`
2. Implement request format generation
3. Implement response parsing
4. Register adapter in registry
5. Add configuration support
6. Write tests

### Custom Adapters

Users can create custom adapters by:

1. Subclassing `LLMProvider`
2. Implementing required methods
3. Registering at runtime
4. Providing configuration

## Example Usage Patterns

### Using OpenAI-Compatible Endpoint

**Configuration**:

```bash
export LLM_PROVIDER=openai
export LLM_API_ENDPOINT=https://api.openai.com/v1
export LLM_API_KEY=sk-...
export LLM_MODEL=gpt-4
```

### Using Anthropic Claude

**Configuration**:

```bash
export LLM_PROVIDER=anthropic
export LLM_API_ENDPOINT=https://api.anthropic.com/v1
export LLM_API_KEY=sk-ant-...
export LLM_MODEL=claude-3-opus-20240229
```

### Using Local LLM

**Configuration**:

```bash
export LLM_PROVIDER=openai
export LLM_API_ENDPOINT=http://localhost:1234/v1
export LLM_API_KEY=not-needed
export LLM_MODEL=local-model
```

### Using Custom Endpoint

**Configuration**:

```bash
export LLM_PROVIDER=custom
export LLM_API_ENDPOINT=https://my-llm.example.com/generate
export LLM_API_KEY=custom-key
export LLM_MODEL=my-model
export LLM_CUSTOM_REQUEST_TEMPLATE='{"prompt": "{{messages}}", "model": "{{model}}"}'
export LLM_CUSTOM_RESPONSE_PATH='$.result.text'
```

## Future Enhancements

### Planned Features

- **Multi-Provider Fallback**: Automatically fall back to alternative provider on failure
- **Load Balancing**: Distribute requests across multiple providers
- **Cost Tracking**: Track and report API costs per provider
- **Provider Benchmarking**: Compare response quality and latency
- **Async Batch Processing**: Process multiple requests in parallel
- **Response Caching**: Cache responses for identical prompts

### Provider Support Roadmap

- **Phase 1** (Initial): OpenAI, Anthropic
- **Phase 2**: Local LLMs (Ollama, LocalAI)
- **Phase 3**: Azure OpenAI, Google Gemini
- **Phase 4**: Hugging Face, Cohere
- **Phase 5**: Custom provider framework

## Migration Guide

### From Hardcoded OpenAI

**Before**:
Direct OpenAI SDK usage

**After**:
Use provider abstraction with OpenAI adapter

**Benefits**:

- Test with cheaper/faster providers
- Switch providers without code changes
- Use local LLMs for development

### Configuration Migration

**Old Environment Variables**:

```bash
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4
```

**New Environment Variables**:

```bash
LLM_PROVIDER=openai
LLM_API_ENDPOINT=https://api.openai.com/v1
LLM_API_KEY=sk-...
LLM_MODEL=gpt-4
```

## Summary

The LLM Provider abstraction provides:

- **Flexibility**: Use any LLM provider
- **Maintainability**: Single interface for all providers
- **Testability**: Easy to mock and test
- **Extensibility**: Add new providers without core changes
- **Configuration**: Environment-based provider selection

This design ensures the voice bot tester can work with any LLM service, making it future-proof and adaptable to changing requirements and available services.
