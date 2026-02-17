# Task Management Rule

## Overview

All development work should reference and update the persistent task list in the memory bank to maintain continuity across sessions.

## Location

The canonical task list is maintained at: `.kilocode/rules/memory-bank/tasks.md`

## When Starting a New Task/Session

1. **Read Memory Bank**: Always start by reading ALL memory bank files (required by memory-bank-instructions.md)
2. **Check Task List**: Specifically review `tasks.md` to understand:
   - What has been completed
   - What is currently in progress
   - What are the next priorities
3. **Reference Context**: Cross-reference with `context.md` for current project state

## During Work

1. **Track Progress**: As you complete subtasks, note them
2. **Update Per Session**: Update the task list at logical milestones or when requested
3. **Document Blockers**: If encountering issues, document them in the "Known Issues" section

## Before Ending a Session

1. **Update tasks.md**: Mark completed tasks, update in-progress tasks
2. **Update context.md**: Update the "Current State" and "Latest Commit" fields
3. **Commit Changes**: Include memory bank updates in git commits when they represent significant progress

## Task Status Indicators

Use these status markers in tasks.md:

- `[ ]` - Pending/Not started
- `[-]` - In progress
- `[x]` - Completed

## Task Organization

Tasks should be organized by:

- **Feature/System** (e.g., "Booking System", "Video Intake")
- **Phase** (e.g., "Phase 1: Database Models", "Phase 2: Migration")
- **Priority/Dependency Order**

## Example Workflow

```markdown
### Session Start
1. Read all memory bank files
2. Note from tasks.md: "Booking System - Phase 1 complete"
3. See next task: "Phase 2: Database Migration"

### During Work
- Complete migration file creation
- Test migration
- Note completion internally

### Session End
- Update tasks.md: Mark Phase 2 as [x] completed
- Update context.md: Latest commit, current focus
- Commit with message referencing completed phase
```

## Benefits

- **Continuity**: Future sessions know exactly where to pick up
- **Accountability**: Clear record of what's been done
- **Planning**: Easy to see what's remaining
- **Context**: Understand dependencies and priorities

## Integration with Memory Bank

This rule works with:

- `memory-bank-instructions.md` - Core memory bank system
- `tasks.md` - The actual task list
- `context.md` - Current state tracking
- `conventions.md` - Project conventions

## Notes

- Task list maintained independently of in-session todo tracking tool
- Both can be used simultaneously (in-session for immediate work, tasks.md for persistence)
- Always prefer updating tasks.md for work that spans multiple sessions
