# GLOSSARY.md Format

## Structure

```md
# {Context Name}

{One or two sentence description of what this context is and why it exists.}

## Language

**Order**:
{One or two sentence definition of what the term IS, not what it does.}
_Avoid_: Purchase, transaction

**Invoice**:
A request for payment sent to a customer after delivery.
```

## Rules

- **Be opinionated:** pick one canonical term per concept. Add `_Avoid_` only when false friends, legacy names, or colliding terms actually cause confusion; omit it for self-contained terms.
- **Keep definitions tight:** one or two sentences max, defining what the concept IS.
- **Non-obvious domain distinctions only:** exclude generic programming concepts (timeouts, utilities, error types) and self-evident code types whose name and structure already explain them.
- **Group under subheadings** only when natural clusters emerge.

## Multi-context map (`GLOSSARY-MAP.md`)

When a repo uses multiple bounded contexts, list them and their relationships in root `GLOSSARY-MAP.md`:

```md
# Context Map

## Contexts

- Ordering (`src/ordering/GLOSSARY.md`): receives and tracks customer orders
- Billing (`src/billing/GLOSSARY.md`): generates invoices and processes payments

## Relationships

- Ordering -> Billing: Ordering emits `OrderPlaced`; Billing generates invoices
```

Layout selection follows [project-design/SKILL.md](SKILL.md#layout). When multiple contexts exist and ownership of a new term is unclear, ask.
