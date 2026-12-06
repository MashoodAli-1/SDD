---
name: visualize-well
description: Apply whenever the agent chooses, creates, edits, or reviews an information visualization, whether requested or initiated by the agent. Covers charts, diagrams, maps, tables, dashboards, and infographics, including UML, BPMN, DMN, architecture, and business rules. Provides quality guidance alongside the chosen tool or format's workflow.
---

# Visualize Well

Make the reader's question easy to answer accurately. Preserve the user's purpose and format; scale effort to the task.

## Choose

Start with the audience, question, evidence, and necessary scope. Define what the reader must understand or do. Prefer a table or prose when it answers more directly.

- Quantities: aligned bars/dots for comparison; lines for change along a meaningful continuous axis; distributions for spread; scatterplots for association.
- Behavior: flows/BPMN for work; sequence diagrams for exchanges; state machines for lifecycles.
- Structure: ER/class diagrams for entities and cardinalities; architecture views for system boundaries; trees/networks for relationships; maps when geography matters.
- Rules: decision tables for conditions and outcomes; DMN requirements diagrams for decision dependencies. Keep decision logic distinct from process routing.

Choose by task, not familiarity or appearance. Match visual channels to data types. Use formal notation accurately; check unfamiliar semantics against its specification.

## Compose

- Give each view a clear purpose and boundary. Separate abstraction levels; link overview and detail without hiding consequential exceptions.
- Define symbols, arrow meanings, and direction. Use specific labels near their objects and consistent names across views.
- Group related information, establish reading order, and reduce crossings, overlap, and competing emphasis. Remove clutter without deleting necessary meaning; avoid arbitrary element limits.
- Preserve scales, units, populations, dates, missingness, and uncertainty. Check aggregation and proportional size encoding. Magnitude bars normally start at zero; association alone does not establish causation.
- Use color according to meaning, with labels or other cues. Keep text and marks readable at the delivery size; provide an equivalent textual explanation.

## Verify and deliver

Check values and relationships against sources. Check that simplification preserves meaning and related views agree. Trace a normal case and a consequential exception; check relevant boundaries, rule gaps/overlaps, cardinalities, or totals. Distinguish facts, assumptions, proposals, and synthetic examples.

Inspect the actual rendering for clipping, ambiguity, and unreadable labels. Check the intended screen or print size and relevant interactions. Can the intended reader answer the question without additional coaching? Distinguish factual, notation, rendering, and comprehension checks; state material verification limits.

Match the destination. For static previews and document uploads, embed readable content and rendered figures; bundled JavaScript alone is not a static export. Retain editable sources and reproducible inputs when useful. Deliver the visual and essential interpretation without narrating this checklist.
