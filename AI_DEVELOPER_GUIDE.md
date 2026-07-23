# AI_DEVELOPER_GUIDE.md

> Version: 1.0
> Project: Crypto Hunter OS
> Status: Active

---

# 1. Purpose

This document is the primary development specification for **Crypto Hunter OS**.

Every AI assistant, developer or contributor **must follow this document**.

If generated code conflicts with this document:

> **The code is wrong. The document is the source of truth.**

---

# 2. Project Overview

Crypto Hunter OS is a personal crypto opportunity management system.

The goal is **NOT** to build another airdrop website.

The goal is to build a system that answers one simple question:

> **What should I do today to maximize my chances of future crypto rewards?**

The system should manage every crypto opportunity in one place.

Examples:

* Retrodrops
* Testnets
* Galxe
* Layer3
* Zealy
* Ambassador programs
* P2P opportunities
* Future opportunity types

---

# 3. MVP Goal

Version 0.1 must solve only one problem.

A user opens Telegram and immediately sees:

* today's tasks
* completed tasks
* pending tasks

Nothing more.

If the MVP cannot help the user organize today's crypto work,
it has failed.

---

# 4. Core Principles

Every implementation MUST follow these principles.

## 4.1 KISS

Always choose the simplest solution.

Avoid unnecessary abstractions.

---

## 4.2 YAGNI

Do not implement features "for the future".

Build only what is required today.

---

## 4.3 DRY

Never duplicate business logic.

If the same code appears twice,
consider extracting it.

---

## 4.4 SOLID

Every module should have one responsibility.

---

## 4.5 Readability First

Readable code is preferred over clever code.

Future maintenance is more important than saving a few lines.

---

# 5. Tech Stack

Python 3.13

SQLite

SQLAlchemy ORM

Aiogram

Pydantic

python-dotenv

pytest

Ruff

uv

FastAPI is planned for future versions.

It is NOT part of MVP.

---

# 6. Architecture

Project uses a layered architecture.

Telegram

↓

Handlers

↓

Services

↓

Repositories

↓

Database

Rules:

Handlers

* receive commands
* validate input
* call services

Handlers MUST NOT contain business logic.

Services

* business rules
* calculations
* workflow

Repositories

* database operations only

Repositories MUST NOT contain business logic.

---

# 7. Folder Structure

```
crypto-hunter/

app/
    core/
    database/
    handlers/
    models/
    repositories/
    services/
    utils/

tests/

data/

main.py
```

Every folder has a single responsibility.

---

# 8. Database Rules

Current database:

SQLite

Reason:

* zero configuration
* portable
* fast development
* Raspberry Pi friendly

All database access MUST use SQLAlchemy ORM.

Raw SQL is forbidden unless there is a documented performance reason.

Business logic must never depend on SQLite-specific features.

Future migration to PostgreSQL must require only a configuration change.

---

# 9. Coding Standards

Maximum nesting depth:

3

Prefer early return.

Functions should ideally stay below ~50 lines.

Classes should have one responsibility.

Variable names must be descriptive.

Good:

```
wallet_repository
daily_plan_service
```

Bad:

```
data
obj
tmp
test123
```

Avoid magic numbers.

Use constants.

---

# 10. Error Handling

Never silently ignore exceptions.

Bad:

```
try:
    ...
except:
    pass
```

Good:

* catch specific exception
* log it
* return meaningful result

---

# 11. Logging

Never use print() for application logic.

Use logging module.

Every important operation should be logged.

Examples:

* application started
* database connected
* task completed
* unexpected exception

---

# 12. AI Development Rules

Before writing any code the AI must:

1. Understand the task.
2. Check existing architecture.
3. Reuse existing code whenever possible.
4. Avoid duplicate implementations.
5. Explain implementation plan before coding.

AI must never invent architecture.

AI must follow existing project structure.

---

# 13. Forbidden

The following are prohibited unless explicitly approved.

❌ Business logic inside handlers

❌ Global mutable variables

❌ Hardcoded secrets

❌ SQL inside handlers

❌ Duplicate services

❌ Copy/Paste implementations

❌ Circular imports

❌ Huge classes

❌ Huge functions

---

# 14. Git Rules

Small commits.

One task per commit.

Commit example:

```
feat(tasks): add daily task repository

fix(database): correct wallet relation

refactor(service): simplify daily planner
```

---

# 15. Definition of Done

A task is completed only if:

* architecture respected
* code builds
* code formatted
* lint passes
* tests pass
* documentation updated
* no duplicated logic
* no TODO left without explanation

If one item is missing,
the task is NOT done.

---

# 16. First Development Goal

The first usable version must allow:

* create user
* create wallet
* create opportunity
* create task
* mark task as completed
* show today's tasks inside Telegram

Everything else belongs to future versions.

---

# 17. Philosophy

Crypto Hunter OS is not a crypto news platform.

It is not an airdrop listing website.

It is not another dashboard.

Crypto Hunter OS is a **personal operating system for crypto opportunities**.

Every feature added to the project must answer one question:

> Does this help the user earn more or save time?

If the answer is **No**,

the feature should not be implemented.
