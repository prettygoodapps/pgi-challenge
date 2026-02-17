# No Code in Documentation Rule

## Strict Rule: Separation of Documentation and Code

**CRITICAL**: Architectural design documents, plans, and all other documentation files **MUST NOT** include code implementations.

## Rules

1. **Documentation files** (`.md`, design docs, architecture docs, planning docs) should contain:
   - Design concepts and principles
   - Architecture diagrams (using Mermaid)
   - Component descriptions
   - Interface specifications (describing what, not how)
   - System flows and interactions
   - Technology stack decisions
   - File structure and organization
   - API contracts (describing endpoints, not implementing them)

2. **Code files** (`.py`, `.ts`, `.js`, etc.) are the ONLY place for:
   - Actual implementations
   - Code examples
   - Function definitions
   - Class implementations
   - Configuration code

3. **Documentation MAY include**:
   - Interface signatures (e.g., `function_name(param: type) -> return_type`)
   - API endpoint descriptions (e.g., `POST /api/call` - initiates a call)
   - Class/module structure (e.g., "CallManager class handles call lifecycle")
   - Configuration examples in abstract form

4. **Documentation MUST NOT include**:
   - Function implementations
   - Code blocks with actual working code
   - Full class definitions with method bodies
   - Executable scripts in markdown

## Purpose

- **Clarity**: Documentation focuses on "what" and "why", code focuses on "how"
- **Maintainability**: Code changes don't require doc updates for implementation details
- **Single Source of Truth**: The codebase is the authoritative implementation
- **Efficiency**: Reduces duplication and keeps docs focused on high-level design

## Enforcement

- All architecture and design documents are reviewed to ensure no code implementations
- Planning documents describe tasks to create code files, not code itself
- Code reviews verify that implementations exist in proper source files

## Example

✅ **Good - Architecture Doc**:

```
The CallManager component handles the lifecycle of Twilio calls. It exposes methods to:
- Initiate calls: `initiate_call(phone_number: str) -> CallSession`
- Monitor call status
- Handle call events
```

❌ **Bad - Architecture Doc**:

```python
class CallManager:
    def initiate_call(self, phone_number: str) -> CallSession:
        client = Client(self.account_sid, self.auth_token)
        call = client.calls.create(...)
        return CallSession(call)
```

The bad example should be in a source file like `src/call_manager.py`, not in documentation.
