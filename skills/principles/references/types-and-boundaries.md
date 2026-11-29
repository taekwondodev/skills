# Types, Domain Models, and Boundaries

## Model the Domain

Encode domain rules in data structures instead of scattering them across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

- Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map or discriminated union instead of repeated branching across files, and a normalized collection where the access pattern calls for it.
- Keep boring code when the shape is clear, local, and unlikely to grow. Distrust abstractions that add indirection without removing branches or invalid states.
- The tell that you skipped this: a feature grows an if/else chain by one more branch, or adds a second boolean that must stay in sync with the first.

## Boundary Discipline

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Parse raw data into domain types there, and keep transport and framework types out of the internal surface.

- Inside the boundary, trust intrinsic input invariants established there: no repeated validation or redundant nil checks.
- A rule depending on stored or mutable state is not an input invariant; evaluate it in the operation that owns that state.
- Keep business logic in pure functions with thin framework shells.
- Reject missing required configuration at startup rather than failing later.
- Use secure defaults and least privilege; insecure behavior requires explicit opt-in.
- Keep secrets out of code, logs, errors, traces, and comments.

## Type System Discipline

Make the compiler reject mismatched primitives, unproven casts, and unhandled variants. Prefer defining errors out of existence over proliferating handlers.

- **Construct valid shapes.** Build types from allowed values (e.g., head plus rest for a non-empty list, start plus duration for a valid range) instead of restricting loose types with runtime checks.
- **Brand semantic primitives.** When two arguments share a primitive type with different meanings (`UserId` vs `OrderId`), brand or newtype them.
- **Do not lie to the type system.** Trace every `any`, cast, or non-null assertion back to the boundary that should prove it.
- **Enforce exhaustive matching.** Adding an unhandled variant must fail compilation (`never` check in TypeScript, unannotated `match` in Rust, `-Werror=incomplete-patterns`, sealed classes).
- **Keep representations private.** Expose only what callers need.
- **Derive from authoritative schemas.** Generate or derive types from protobuf, OpenAPI, GraphQL, migrations, or token files rather than duplicating them.
- **Strengthen only where partiality appears.** Push a runtime assertion, null check, or "unreachable" throw up into the type, then stop. Prefer total functions (`sum` takes a plain list; `head` demands a non-empty one). Extra precision that prevents no panic costs reuse and buys no safety.
