# Conventions — LivingNewPaths Platform

## Code Generation Rules

### Actual Code Files, Not Documentation

When generating code:

- **DO**: Write actual code files (`.ts`, `.tsx`, `.py`, etc.) in the appropriate project directories
- **DO**: Create proper file structure matching the monorepo layout
- **DO**: Reference code files from documentation if needed
- **DON'T**: Write code examples in markdown files as the implementation
- **DON'T**: Use markdown files as a substitute for actual source code

**Example**:

```
✓ Good: Create services/api/main.py with actual FastAPI code
✗ Bad: Document FastAPI code in architecture.md without creating the file
```

## File Organization

### Source Code Location

- Frontend apps: [`apps/site/`](apps/site/), [`apps/portal/`](apps/portal/)
- Backend services: [`services/api/`](services/api/), [`services/worker/`](services/worker/)
- Shared packages: [`packages/`](packages/), [`shared/`](shared/)
- Infrastructure: [`docker/`](docker/), compose files in root

### Documentation Location

- Memory bank: [`.kilocode/rules/memory-bank/`](.kilocode/rules/memory-bank/)
- Project docs: [`docs/`](docs/) (when created)
- README files: In respective component directories

## Development Workflow

### When Creating Features

1. Write actual implementation files in proper directories
2. Update memory bank if architecture/patterns change
3. Reference implementation files in documentation when needed
4. Keep documentation focused on "why" not "how"

### Documentation Purpose

- Architecture decisions and patterns
- System design and relationships
- Context and current state
- Not a replacement for actual code

## Code Style

### TypeScript/React

- Strict TypeScript mode
- Functional components with hooks
- Server components by default (Next.js)
- Named exports preferred

### Python

- Type hints required
- Async/await for I/O operations
- Pydantic models for validation
- Black formatting, Ruff linting

### File Naming

- TypeScript: `camelCase.ts`, `PascalCase.tsx` (components)
- Python: `snake_case.py`
- Config files: `kebab-case.yml`, `kebab-case.json`

## Monorepo Conventions

### Package Naming

- Scoped packages: `@lnp/ui`, `@lnp/types`, `@lnp/api-client`
- Python packages: `lnp_shared`, `lnp_api`, `lnp_worker`

### Import Paths

- TypeScript: Use workspace aliases (`@lnp/ui`)
- Python: Use Poetry path dependencies

### Shared Code

- UI components in [`packages/ui/`](packages/ui/)
- TypeScript types in [`packages/types/`](packages/types/)
- Python utilities in [`shared/python/`](shared/python/)

## Git Workflow

### Commit Messages

- Conventional Commits format
- `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`
- Include component scope: `feat(api): add Mux webhook handler`

### Branching

- `main` - production-ready code
- `develop` - integration branch
- `feature/` - new features
- `fix/` - bug fixes

## Docker Conventions

### Image Naming

- Format: `lnp-{service}:{tag}`
- Tags: git SHA for production, `latest` for dev
- Registry: `registry.veritatem.tech/lnp-{service}:{tag}`

### Service Names

- In compose files: `site`, `portal`, `api`, `worker`, `db`, `redis`
- Consistent across dev and prod

## Environment Variables

### Naming Convention

- SCREAMING_SNAKE_CASE
- Prefix with service: `API_DATABASE_URL`, `WORKER_REDIS_URL`
- No secrets in git

### Configuration Files

- `.env.local` - local development (gitignored)
- `.env.example` - template (committed)
- `.env.production` - production template (committed, no values)
