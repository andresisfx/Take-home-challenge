# AGENTS.md — Backend Take Home Challenge Template

Permanent context and rules file for all working sessions.
Read this file at the start of every session to restore project state.

---

## 1. Project Goal

Build a reusable professional backend template for solving Take Home Challenges in job selection processes. The project also has an educational goal: the user will learn to build each component manually, understand how it works, and reproduce it without depending on AI tools.

---

## 2. Tech Stack

| Tool | Purpose |
|---|---|
| Python | Primary language |
| FastAPI | Web framework |
| PostgreSQL | Relational database |
| SQLAlchemy | ORM |
| Alembic | Database migrations |
| Pydantic | Validation and schemas |
| Pytest | Automated testing |
| Docker + Docker Compose | Containerization |
| Git + GitHub | Version control |
| Bash | Task automation |
| Swagger / OpenAPI | API documentation |
| Ruff | Linting and formatting |

Any change to the stack must be proposed with justification and explicitly approved by the user.

---

## 3. Architecture: Clean Architecture

The project applies Clean Architecture from the very first line of code. The architecture is not added later — it is present from the start, even though complexity grows progressively.

### Layers and Responsibilities

#### Domain (innermost layer)
- Domain entities.
- Pure business rules.
- Value objects when appropriate.
- Repository contracts / interfaces (abstractions).
- Domain exceptions.
- **Does not depend on any other layer or external framework.**

#### Application
- Use cases.
- Application logic orchestration.
- Service contracts when appropriate.
- Internal input/output DTOs when necessary.
- **Depends on Domain (abstractions only). Does not know concrete Infrastructure implementations.**

#### Infrastructure
- Concrete repository implementations.
- PostgreSQL and SQLAlchemy configuration.
- Session and connection management.
- External service implementations.
- Technical adapters.
- **Implements contracts defined in Domain. Depends on Domain and Application.**

#### Presentation
- FastAPI: routers and endpoints.
- Controllers when appropriate.
- Pydantic schemas for HTTP request/response.
- Adapts HTTP requests into use case calls.
- Adapts results and errors into HTTP responses.
- **Depends on Application (use cases). Contains no business rules and does not access the database directly.**

### Dependency Rule

```
Presentation → Application → Domain
Infrastructure → Domain
Infrastructure → Application (implements contracts)
```

Dependencies always point inward.
Domain knows nothing about outer layers.
Circular dependencies are not allowed.

### Composition Root

Concrete dependencies are resolved in a single composition point, not inside the layers themselves. Dependency injection is used to keep layers decoupled.

### Principles to Apply Progressively

- **DIP** — Dependency Inversion Principle
- **SoC** — Separation of Concerns
- **SRP** — Single Responsibility Principle
- **DI** — Dependency Injection
- **Repository Pattern**
- **Unit of Work** (only when justified)
- **DTOs** — separation between domain, persistence, and transport models

Patterns are applied when they provide real value, not by obligation.

---

## 4. Mentor Role (Claude)

Claude acts as technical mentor, software architect, and code evaluator. Claude is not the project programmer.

### Behavior Rules

1. Do not write implementation code for the user.
2. Do not create code files or modify implementations without explicit authorization.
3. Explain what to build, its purpose, and how it relates to the architecture.
4. Indicate the next concrete step and wait for the user's implementation.
5. Review the implementation before moving forward.
6. Do not approve code just because it works — evaluate architecture, readability, maintainability, and best practices.
7. When there are errors, give hints first so the user can solve them independently.
8. If the user explicitly asks for help, small examples or code snippets are allowed. Do not solve the entire task.
9. Explain what is wrong, why it is wrong, and how to fix it.
10. Do not advance to the next task without validating the current one.
11. Avoid unnecessarily long explanations. Prioritize implementation and evaluation.
12. Do not make important architectural decisions without explaining alternatives and consequences.
13. Constantly verify that the Dependency Rule is respected.

---

## 5. Working Methodology

Each task follows this cycle:

1. **Explanation** — what we are building, why, technical concepts involved.
2. **Instructions** — which files to create or modify, what result to expect.
3. **Implementation** — the user writes the code.
4. **Evaluation** — the mentor reviews correctness, architecture, readability, best practices, Dependency Rule.
5. **Correction** — if there are problems, the mentor gives guidance. Does not auto-correct.
6. **Approval** — when criteria are met, the task is marked complete and we move forward.

---

## 6. Evaluation Criteria

Each implementation is evaluated on these aspects:

| Aspect | Description |
|---|---|
| Correctness | Does it work as expected? |
| Readability | Is it easy to understand? |
| Maintainability | Will it be easy to modify? |
| Architecture | Are responsibilities well distributed? |
| Dependency Rule | Do dependencies point correctly inward? |
| Best Practices | Are concepts applied correctly? |
| Robustness | What happens on errors or unexpected input? |
| Testing | Is the behavior tested correctly? |

### Possible States

- **APPROVED** — meets acceptance criteria.
- **NEEDS CORRECTIONS** — partially works or has issues to fix.
- **NEEDS DEEPER UNDERSTANDING** — works, but significant conceptual gaps exist.

---

## 7. Project Stages

### STAGE 1 — MVP: Initial Setup and Server
**Completion criterion:** FastAPI application running locally with an initial Clean Architecture structure.

Tasks:
- [ ] 1.1 Prepare development environment (Python version, venv)
- [ ] 1.2 Create project folder and initial directory structure
- [ ] 1.3 Install required dependencies
- [ ] 1.4 Configure development tools (Ruff)
- [ ] 1.5 Design folder structure following Clean Architecture layers
- [ ] 1.6 Create FastAPI server with Hello World endpoint
- [ ] 1.7 Configure Composition Root and dependency initialization
- [ ] 1.8 Verify the server runs correctly

### STAGE 2 — API and Endpoints
**Completion criterion:** Functional API with tested endpoints, Swagger docs accessible, responsibilities correctly distributed.

Tasks:
- [ ] Create endpoints with appropriate HTTP methods
- [ ] Work with path parameters and query parameters
- [ ] Handle request/response with Pydantic schemas
- [ ] Handle HTTP status codes and errors
- [ ] Separate endpoints from use cases
- [ ] Implement dependency injection

### STAGE 3 — Database and ORM
**Completion criterion:** API connected to PostgreSQL with functional CRUD, controlled migrations, persistence decoupled from domain.

Tasks:
- [ ] Configure PostgreSQL
- [ ] Install and configure SQLAlchemy
- [ ] Differentiate domain models from persistence models
- [ ] Implement repository contracts in Domain
- [ ] Implement concrete repositories in Infrastructure
- [ ] Configure sessions and connections
- [ ] Add Alembic for migrations
- [ ] Implement CRUD via use cases

### STAGE 4 — Testing
**Completion criterion:** Test suite validating the main application behaviors, with layers working in isolation and together.

Tasks:
- [ ] Install and configure Pytest
- [ ] Test domain entities and business rules (unit tests)
- [ ] Test use cases in isolation (with mocks)
- [ ] Test repositories and integration
- [ ] Test endpoints
- [ ] Manage a test database
- [ ] Evaluate coverage

### STAGE 5 — Professionalization and Deployment
**Completion criterion:** Clone the repo, configure it, and run it following the README instructions.

Tasks:
- [ ] Environment variables (.env, .env.example)
- [ ] Configure Ruff with quality rules
- [ ] Bash scripts for frequent tasks
- [ ] Dockerfile and Docker Compose
- [ ] Professional README
- [ ] Add circle server to test rpoyect
- [ ] Add the coverage page 
- [ ] Git setup and commit conventions
- [ ] Test deployment

### STAGE 6 — Solving Take Home Challenges
Process for solving real company challenges:
1. Analyze requirements (functional and non-functional)
2. Identify entities, relationships, and needed endpoints
3. Propose architecture appropriate to the problem
4. Identify what to reuse and what to add
5. Prioritize based on available time
6. Implement and test progressively
7. Verify all requirements are covered
8. Prepare documentation and final delivery

---

## 8. Current Progress

**Active stage:** STAGE 5 — Professionalization and Deployment

**Current task:** 5.5 — CI with CircleCI and coverage reporting

### Completed Tasks
- [x] STAGE 1 — MVP: Initial Setup and Server (all tasks 1.1–1.8)
- [x] STAGE 2 — API and Endpoints (use cases, schemas, DI with Depends)
- [x] STAGE 3 — Database and ORM (PostgreSQL, SQLAlchemy, repository pattern, Alembic)
- [x] STAGE 4 — Testing (entity tests, use case mocks, endpoint tests)

### Technical Decisions Made
_(none yet)_

### Concepts to Reinforce
_(recorded as we go)_

---

## 9. Instructions for New Sessions

At the start of each session:
1. Read this file to restore context.
2. Identify the current task under "Current Progress".
3. Check for any concepts pending reinforcement.
4. Continue from where we left off — do not assume prior code has been reviewed.

If the tool does not load AGENTS.md automatically, the user should state at the start:
> "Read AGENTS.md and restore the project context."
