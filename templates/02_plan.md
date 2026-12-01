# {Feature Name} - Technical Plan

> Last updated: {DATE}
> Status: Planning
> Context: `./01_context.md`

---

## Overview

{Brief summary of the technical approach}

<!-- Keep the sections below that apply to this feature and delete the rest. -->

---

## Database Schema

### New Tables

```sql
-- {Table description}
CREATE TABLE "{TableName}" (
    "id" SERIAL PRIMARY KEY,
    -- fields
    "createdAt" TIMESTAMP DEFAULT NOW(),
    "updatedAt" TIMESTAMP DEFAULT NOW()
);
```

### Schema Changes

| Table | Change | Migration |
|-------|--------|-----------|
| {Table} | {Add column / Modify / etc.} | {migration name} |

---

## API Endpoints

| Method | Path | Description | Auth |
|--------|------|-------------|------|
| GET | /{resource} | List all | {Role} |
| POST | /{resource} | Create new | {Role} |
| GET | /{resource}/:id | Get by ID | {Role} |
| PATCH | /{resource}/:id | Update | {Role} |
| DELETE | /{resource}/:id | Delete | {Role} |

---

## File Structure

### New Files

```
src/
├── {module}/
│   ├── {module}.controller.ts
│   ├── {module}.service.ts
│   ├── {module}.module.ts
│   ├── dto/
│   │   ├── create-{module}.dto.ts
│   │   └── update-{module}.dto.ts
│   └── entities/
│       └── {module}.entity.ts
```

---

## Implementation Phases

| Phase | Name | Depends on | What it delivers |
|-------|------|-----------|------------------|
| 1 | {Phase name} | None | {What someone can look at when it is done} |
| 2 | {Phase name} | 1 | |
| 3 | {Phase name} | 2 | |

---

## How we will know it works

For each thing the feature has to do, the check that would show it and what the check runs against.

| What must work | How it is checked | Against |
|----------------|-------------------|---------|
| {behaviour, in the user's terms} | {command, walk-through, measurement} | {the real system, or the stand-in used} |

---

## Stand-ins

What takes the place of something real while the feature is built: a mock, a simulator, a local service, a staging copy.

| Real thing | Stand-in | What the stand-in cannot show | First use of the real thing |
|------------|----------|-------------------------------|-----------------------------|
| | | | |

---

## Rules that span phases

Rules more than one phase has to keep, each with the phase that sets it up.

| # | Rule | Set up in | How it is checked |
|---|------|-----------|-------------------|
| R1 | | Phase {N} | |

---

## Access Control

| Role | Permissions |
|------|------------|
| {Role} | {What they can do} |

---

## Configuration

| Variable | Purpose | Default |
|----------|---------|---------|
| {VAR} | {Purpose} | {Default} |

---

## Frontend State Management

> Include this section when the feature has a frontend with async data sources (APIs, blockchain, WebSocket, etc.) and no UI mockup is provided. Remove if not applicable.

### Data Sources & Latency

| Source | Write → Read Latency | UI During Gap | Invalidation Strategy |
|--------|----------------------|---------------|----------------------|
| {API/chain/cache} | {ms/s/blocks} | {loading/optimistic/disabled} | {poll/refetch/cancel-set/event} |

### Persistence Strategy

| State | Storage | Survives Refresh | Notes |
|-------|---------|-----------------|-------|
| {state name} | {memory/sessionStorage/localStorage/server/URL} | {yes/no} | {why} |

### Initialization Order

```
1. {First available} — {what depends on it}
2. {Second} — {gated by what}
3. {Queries enabled after dependencies ready}
```

### User Action Constraints

| Action | Disabled When | Shows During | Enabled After |
|--------|--------------|--------------|---------------|
| {button/action} | {condition} | {loading state} | {confirmation event} |

---

## Testing Strategy

| Type | Scope | Priority |
|------|-------|----------|
| Unit | Service logic | High |
| Integration | API endpoints | High |
| E2E | Full workflows | Medium |
