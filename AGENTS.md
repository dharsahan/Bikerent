# AGENTS.md

## Technical & Architectural Directives

This repository hosts the code for a P2P Vehicle Aggregator Platform. All contributions must adhere to the following architectural guidelines as defined in the Strategic Blueprint.

### 1. Core Tech Stack
*   **Monorepo Structure:** The project uses a monorepo structure to separate concerns.
    *   `apps/backend`: NestJS (Node.js) application.
    *   `apps/web-admin`: T3 Stack (Next.js, tRPC, Tailwind CSS) application.
*   **Language:** **TypeScript** is mandatory for all projects. `noImplicitAny` and strict mode should be enabled.
*   **Styling:** Tailwind CSS is the standard for web frontends.

### 2. Backend Architecture (NestJS)
*   **Framework:** Use NestJS for the core API and worker services.
*   **Modules:** Follow NestJS modular architecture (Controllers, Services, Modules).
*   **Data Access:** Use TypeORM or Prisma.
    *   **Transactional Data:** Stored in **PostgreSQL**.
    *   **Telemetry/IoT Data:** Stored in **TimescaleDB** (Hypertable).

### 3. Database Strategy
*   Do not mix high-velocity telemetry data with transactional user data in the same table structure. Use TimescaleDB hypertables for GPS/IoT logs.
*   Ensure all financial transactions are ACID compliant.

### 4. IoT & Telemetry
*   **Protocols:** MQTT is the primary protocol for device communication.
*   **Legacy Support:** A TCP Gateway service (Node.js `net` module) may be required for legacy trackers (e.g., Teltonika/Concox) to parse binary packets before pushing to the message queue.

### 5. Coding Standards
*   **Types:** Define interfaces/DTOs for all API payloads and responses.
*   **Error Handling:** Use global exception filters in NestJS.
*   **Testing:** Unit tests for services are highly encouraged.

### 6. Regulatory Compliance (Context)
*   Remember the "White Plate" vs. "Black Plate" distinction. Logic involving vehicle onboarding must account for regulatory status (Private vs. Commercial).
