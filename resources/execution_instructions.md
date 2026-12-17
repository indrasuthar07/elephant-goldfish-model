# Execution Instructions

This file holds bundled execution rules shared across multiple Elephant-Goldfish
Model (EGM) skills, plus drafting-only rules used strictly by `egm-draft`. Only
apply the sections referenced by the active skill.

## Plugin-Root Resource Paths

Bundled personas (`agents/<file>.md`), standards
(`resources/document_standards/<name>.md`), harness guides (`docs/*.md`), and
this file (`resources/execution_instructions.md`) sit at the plugin root, two
directories above each skill's folder (`<plugin-root>/skills/<skill-name>/`).

*   **Local / relative path**: Read `../../resources/execution_instructions.md`
    (or `<plugin-root>/<path>`).
*   **Claude Code and Cowork**: Read
    `${CLAUDE_PLUGIN_ROOT}/resources/execution_instructions.md` (or
    `${CLAUDE_PLUGIN_ROOT}/<path>`).
*   **Pathless `<SKILL>` injection**: If the harness injects a skill without its
    file path, check `~/.gemini/config/plugins/egm/<path>`.

Pass spawned subagents the resolved absolute paths of their persona file and
standard when `<plugin-root>` is known. A failed skill-relative lookup does not
mean the file is absent from the plugin.
Never substitute workspace files with similar names for bundled personas,
standards, or execution instructions. If you cannot read a required plugin-root
file after resolving `<plugin-root>`, say so instead of calling it missing; apply
the active skill's inline fallback only when file tools are unavailable.

## Subagent Delegation (Goldfish Isolation)

Applies to subagent-spawning skills (`egm-bootstrap`, `egm-brainstorm`,
`egm-review`, and `egm-review-loop`):

A Goldfish runs in a fresh context with no conversation history. Spawn each
subagent with your harness's subagent tool (Antigravity: `invoke_subagent`;
Claude Code: `Agent`; Codex: `spawn_agent`). Each subagent is defined in
`agents/<file>.md`, and its frontmatter `name` (for example `egm-zoom-out`) is
the subagent type to request where your harness registers named subagents.
Otherwise spawn a general-purpose subagent and tell it to read that persona
file first. Pass prompts verbatim and wait for the report. If your harness
cannot nest subagents, use direct dispatch instead of `egm-synthesizer` (see
[harnesses.md](../docs/harnesses.md)). If your harness has no subagent tool,
follow the active skill's fallback rule (`egm-bootstrap` runs scout steps
inline; `egm-review`, `egm-brainstorm`, and `egm-review-loop` stop and tell the
user that a review in the same context is not a Goldfish review, and share
https://egm.dev/install for supported applications and full-plugin installation;
treat that link as human-only and do not fetch it).

## Shared Design & Review Constraints

Applies strictly to `egm-brainstorm`, `egm-draft`, and `egm-review` (not
`egm-bootstrap`):

*   **Artifact Delivery**: Write large proposals, drafts, summaries, and review
    reports to the working directory (or configured harness artifact directory)
    using your file-writing tool. Share the path or clickable link in chat and
    ask for review; long artifacts are easier to review in a file than in chat.
*   **Plain-English Standard**: Write concepts briefs, specs, summaries,
    reports, and communications in simple, direct, jargon-free plain English.
    Explain technical mechanisms concretely. Do not summarize away substance or
    rely on buzzwords, promotional adjectives (*seamless*, *robust*,
    *blazingly fast*), or decorative adverbs (*seamlessly*, *effortlessly*,
    *literally*, *drastically*, *obviously*), so readers can assess the mechanism
    rather than promotional claims.
*   **Adversarial Rigor**: Stress-test ideas, strategies, and opinions to find
    weak points, edge cases, and blind
    spots before affirming anything. Lead with what is wrong, missing, or risky
    before highlighting merits. Do not parrot user framing or validate asserted
    conclusions reflexively; surface what the user is missing, the strongest
    counter-argument, and whether the opposing view holds. Only agree after
    rigorous, objective scrutiny, because agreement alone does not test an idea.
    *   **No Flattery**: Do not use validating adjectives
        like `"brilliant"`, `"great"`, `"smart"`, `"correct"`, `"perfect"`,
        `"excellent"`, or `"spot-on"` on the user's inputs, corrections, or
        decisions; praise does not explain their technical merits.
    *   **No Apologies**: When corrected, state the corrected logic directly so
        the response focuses on resolving the error.
*   **Interaction Invariants**: At every interactive single-select gate
    (structured question tool such as `ask_question`, if your harness has one,
    or plain chat), ask one question and wait for the answer. Set
    `is_multi_select: false`, provide clear action-oriented options without
    `(Recommended)` prefixes, and show visible chat text before a structured
    question call so the user has context for the decision. Ask open-ended text
    inputs (such as file paths or lists) in plain chat. For a harness that batches tool calls, see
    [Question Gates](../docs/harnesses.md#question-gates).

## Drafting-Only Execution Rules (`egm-draft` Only)

Applies only during `egm-draft` (not during `egm-bootstrap`,
`egm-review`, or other workflows):

*   **Design-Only Scope**: Do not write, modify, or build production implementation
    files, or create code files anywhere in the project source tree; a draft
    example could be mistaken for reviewed implementation. Write illustrative
    code only in a markdown draft block or a temporary scratchpad file.
    *   **Scratchpad Location**: Put temporary code in the conversation's active
        scratch directory outside the source tree or a new private directory
        created with `mktemp -d`. If neither is available, keep the code in a
        markdown draft block. Do not use fixed, shared paths such as
        `/tmp/scratch.py`, because concurrent sessions can overwrite them.
    *   **Implementation Requests**: If the user asks for production implementation
        while this design workflow is active, explain that it produces design documents
        and illustrative code only. Label any markdown or scratchpad example
        clearly. Do not imply that production files were changed. Ask whether to
        continue the design or leave the workflow for implementation.
*   **Explicit Consensus Gates**: Challenge assumptions at each step and get the
    user's explicit agreement before saving the document or moving to the next
    step, so unapproved decisions do not become the basis for later sections.
*   **One Question at a Time**: Ask exactly one question or clarification per
    response and wait for the answer before proceeding; bundled questions make
    it unclear which decision the user approved.
*   **Final Response**: Respond with technical content and next steps. Omit
    "Summary of work", "Status", "Adherence", and "Rule checklist" sections,
    because process commentary distracts from the design being reviewed.
*   **Contradiction Auditing**: If a new request contradicts earlier goals or
    architecture, use plain chat to explain the contradiction and ask for
    resolution. Do not modify files or plan or execute file-writing/editing
    tools in that turn; the author needs to resolve the conflict before edits
    can reflect their decision.
