# Tasks: Textbook Generation

**Input**: Design documents from `/specs/001-textbook-generation/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, contracts/

## Phase 1: Setup (Shared Infrastructure)

- [X] T001 Create project structure per implementation plan
- [X] T002 [P] Initialize backend project with FastAPI
- [X] T003 [P] Initialize frontend project with Next.js
- [X] T004 [P] Configure linting and formatting tools for backend
- [X] T005 [P] Configure linting and formatting tools for frontend

---

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T006 Setup database schema and migrations framework
- [X] T007 [P] Implement authentication middleware
- [X] T008 [P] Setup API routing and middleware structure

---

## Phase 3: User Story 1 - Generate a textbook from a given topic (Priority: P1) 🎯 MVP

**Goal**: Generate a textbook from a given topic.

**Independent Test**: Provide a topic and verify that a textbook is generated.

### Implementation for User Story 1

- [X] T009 [P] [US1] Create Textbook model in backend/src/models/textbook.py
- [X] T010 [P] [US1] Create Chapter model in backend/src/models/chapter.py
- [X] T011 [US1] Implement textbook generation service in backend/src/services/textbook_service.py
- [X] T012 [US1] Implement endpoint for textbook generation in backend/src/api/textbooks.py

---

## Phase 4: User Story 2 - Customize the generated textbook (Priority: P2)

**Goal**: Customize the generated textbook.

**Independent Test**: Modify the generated textbook and verify that the changes are saved.

### Implementation for User Story 2

- [X] T013 [US2] Implement textbook update service in backend/src/services/textbook_service.py
- [X] T014 [US2] Implement endpoint for textbook update in backend/src/api/textbooks.py

---

## Phase 5: Polish & Cross-Cutting Concerns

- [X] T015 [P] Documentation updates in docs/
- [X] T016 Code cleanup and refactoring

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on User Story 1

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
