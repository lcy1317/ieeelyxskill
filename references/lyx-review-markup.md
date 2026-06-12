# LyX Review Markup Reference

## Color Blocks

Use:

```lyx
\change_color blue
text
\change_color inherit
```

Recommended mapping:

- `red`: correctness, logic, notation, unit, derivation.
- `orange`: expression, organization, figure/table explanation, terminology.
- `blue`: grammar/style/fluency.
- `green`: bibliography/reference edits.

## Notes

Use collapsed notes for explanations:

```lyx
\begin_inset Note Note
status collapsed

\begin_layout Plain Layout
Revision note: This edit clarifies the subject and removes a dangling relative clause.
\end_layout

\end_inset
```

Place the note immediately after the modified sentence/paragraph.

## Safe Editing Rules

- Preserve inset boundaries exactly.
- Do not edit inside formulas unless the task is mathematical correction.
- Keep citations and references as separate LyX insets.
- For text around citations, adjust only the natural-language fragments before and after the inset.
- Prefer one note per changed paragraph rather than one note per word.

## Common Review-Driven Edits

- "Chinese direct translation": shorten sentence, add explicit subject, remove vague "this mechanism means".
- "AI-like long sentence": split into two or three shorter sentences.
- "Overclaim": replace "completely solves" with "mitigates", "reduces", or "partially addresses".
- "Figure below": use "Fig. X" or "the lower panel of Fig. X".
- "Terminology inconsistency": apply a project-wide term after checking labels and formulas.
