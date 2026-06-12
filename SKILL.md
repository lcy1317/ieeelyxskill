---
name: ieeelyxskill
description: Review, revise, and annotate IEEE-style LyX manuscripts from reviewer comments or language-review reports. Use when Codex is asked to edit .lyx academic papers, improve grammar/expression/logic from review feedback, mark revisions with urgency colors for visual inspection in LyX, add LyX comment notes explaining why each change was made, preserve LyX structure, and invoke ieeebibskill for BibTeX cleanup, bibliography formatting, URL/DOI/month checks, title capitalization, author truncation, and venue abbreviation.
---

# IEEE LyX Review Skill

## Quick Start

Use this skill for review-driven `.lyx` revision.

1. Read the user's review file(s), reviewer comments, or requested scope.
2. Classify each issue as grammar, expression, structure, logic, notation, figure/table explanation, or bibliography.
3. Edit the `.lyx` source directly while preserving LyX syntax.
4. For every substantive edit, add a LyX `Note` immediately after the revised sentence/paragraph explaining why it was changed.
5. Mark revised text with a visible urgency color so the user can inspect changes in LyX.
6. Run structural checks and, if possible, compile/export through LyX or LaTeX.
7. If bibliography work is involved, invoke `ieeebibskill` before final verification.

## Urgency Colors

Use visual color to show review priority:

- **Red**: high-priority logic/notation/unit issues that can affect correctness.
- **Orange**: medium-priority expression, paragraph organization, figure/table explanation, or terminology consistency.
- **Blue**: low-priority grammar, style, concision, and fluency edits.
- **Green**: bibliography/reference cleanup performed through `ieeebibskill`.

Prefer coloring only the revised phrase, sentence, or compact paragraph. Do not color entire sections unless the whole section was rewritten.

## LyX Markup

LyX source is structured text. Preserve all `\begin_layout`, `\end_layout`, `\begin_inset`, and `\end_inset` pairs.

For colored revised text, use LyX text color commands around the edited text.
Use `\color ...`, not `\change_color ...`; `\change_color` is not the normal
LyX source command for visible text color in manuscripts.

```lyx
\color blue
revised sentence here.
\color inherit
```

For the explanatory note immediately after the revision, insert:

```lyx
\begin_inset Note Note
status collapsed

\begin_layout Plain Layout
Revision note: Changed because ...
\end_layout

\end_inset
```

Keep notes short and specific. Explain the reason, not the full review history.

## Review Workflow

### 1. Scope Control

Honor the user's requested scope:

- If they ask to "fix grammar first" or otherwise limit the scope to language, only make grammar/expression edits and avoid model/formula changes.
- If they ask for logic revision, edit notation bridges, assumptions, derivations, and figure explanations.
- If they ask for review response preparation, add comments and produce a concise change summary.

Do not apply every review suggestion blindly. If a suggestion changes technical meaning, only apply it when it is clearly correct or explicitly requested.

### 2. Review Mapping

For each review item, find the corresponding `.lyx` text with exact search first. If exact text is absent, search for key phrases, labels, figure captions, or section names.

Classify each change:

- Grammar/style: correct locally.
- Expression/organization: rewrite sentence or paragraph, preserving claims.
- Logic/notation: add bridge text or clarify assumptions; do not change formulas unless requested.
- Bibliography: switch to `ieeebibskill`.

### 3. Editing Discipline

Before editing, inspect surrounding LyX structure. Make minimal, reviewable edits.

When replacing text:

- Keep citations, references, labels, formulas, and insets intact.
- Do not move `CommandInset citation`, `CommandInset ref`, or formulas unless needed.
- Prefer revising the prose around insets instead of flattening LyX markup.
- Do not delete user notes unless explicitly asked.

Inset spacing rule:

When text must be separated from a following ref/citation/formula inset, follow
the manuscript's normal LyX text-space pattern. In source, this is typically a
plain line containing one normal space between the text and the inset, not an
explicit `\begin_inset space ~` block.

```lyx
Fig.
[one ASCII space line]

\begin_inset CommandInset ref
...
\end_inset
```

In actual `.lyx` source, replace `[one ASCII space line]` with exactly one
ordinary ASCII space on that line.

Use the same pattern for text-to-formula cases such as `reward R_{\mathrm{blk}}`,
`where H_{\mathrm{in}}`, and `implies 0<u_{\mathrm{out}}<u_{\mathrm{in}}`.
Do not use `\begin_inset space ~` for ordinary prose spacing; it represents a
special space and can make revisions visually suspicious in LyX.

Notation-disambiguation rule:

When introducing a derived, perceived, normalized, or effective variable, state
which baseline quantity it is normalized against and which symbol remains a
physical/background quantity. For example, if `H_{\mathrm{net}}` denotes
background network hash rate, do not describe it as a perceived hash rate; use a
separate symbol such as `\hat{H}` for the DAA-perceived equivalent hash rate and
explicitly connect it to the normalized state.

For large rewrites, replace one paragraph at a time and add one explanatory note after the paragraph.

### 4. Bibliography Integration

When references, BibTeX, venue abbreviations, author lists, title capitalization, URL/DOI/month fields, or bibliography formatting appear in the task:

1. Use `ieeebibskill` if it is available at `C:\Users\blurr\.codex\skills\ieeebibskill` or `D:\temp\ieeebibtexskill`.
2. Run its audit script on the target `.bib` file.
3. Apply source-backed fixes.
4. Run its formatter and audit again.
5. Mark bibliography-related manuscript notes in green when a LyX visible note is needed.

Do not use the old `refskill` workflow. This skill integrates `ieeebibskill`.

## Validation

After edits:

1. Count LyX structure markers:

```powershell
$txt = Get-Content -Raw -LiteralPath .\paper.lyx
foreach($p in @('\begin_inset','\end_inset','\begin_layout','\end_layout')) {
  "$p " + ([regex]::Matches($txt, [regex]::Escape($p))).Count
}
```

The begin/end counts must match.

2. Search for leftover high-risk phrases from the review.
3. If `lyx` is installed, export/compile. If not, report that only text-structure validation was possible.
4. Summarize changed areas by priority color and scope.

## Helper Script

Use `scripts/make_lyx_revision_block.py` to generate a colored LyX replacement block plus note when manual construction would be error-prone.
