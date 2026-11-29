# Standards Review Smell Baseline

Fowler code smells used as heuristics by the Standards reviewer, not hard violations. Project conventions and the approved design override this baseline. Cite a concrete hunk and justified improvement.

- **Mysterious Name:** name hides what a function, variable, or type holds or does -> rename for clarity.
- **Duplicated Code:** same logic shape repeated across hunks/files in the diff -> extract and reuse.
- **Feature Envy:** method relies on another object's data more than its own -> move onto the owning type where boundaries allow.
- **Data Clumps:** same fields or parameters travel together -> group into a domain type when ownership justifies it.
- **Primitive Obsession:** raw primitive/string representing a distinct domain concept -> brand or wrap per [Type System Discipline](../../principles/references/types-and-boundaries.md#type-system-discipline).
- **Repeated Switches:** same `switch`/`if` dispatch duplicated across files -> model with a union, map, or state machine per [Model the Domain](../../principles/references/types-and-boundaries.md#model-the-domain).
- **Shotgun Surgery:** one logical change forces scattered edits across many modules -> co-locate what changes together.
- **Divergent Change:** one module changes for several unrelated reasons -> split by responsibility.
- **Speculative Generality:** unused hooks, parameters, or abstractions -> delete and inline.
- **Message Chains:** deep `a.b().c().d()` navigation exposing internals -> hide behind one method on the owner.
- **Middle Man:** wrapper that only delegates onward -> inline per [Minimize Reader Load](../../principles/references/scope-and-readability.md#minimize-reader-load).
- **Refused Bequest:** subclass overrides or ignores most inherited behavior -> replace inheritance with composition.
