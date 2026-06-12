# LyX Review Markup Reference

## Color Blocks

Use:

```lyx
\color blue
text
\color inherit
```

Recommended mapping:

- `red`: correctness, logic, notation, unit, derivation.
- `orange`: expression, organization, figure/table explanation, terminology.
- `blue`: grammar/style/fluency.
- `green`: bibliography/reference edits.

## Spaces Around Insets

When revised prose puts a word directly before a reference, citation, or formula
inset, use the manuscript's normal LyX text-space pattern. Do not insert an
explicit `\begin_inset space ~` block for ordinary prose spacing.

```lyx
Fig.
[one ASCII space line]

\begin_inset CommandInset ref
...
\end_inset
```

In actual `.lyx` source, replace `[one ASCII space line]` with exactly one
ordinary ASCII space on that line.

Apply the same rule to text-to-formula cases such as `threshold H_{\mathrm{in}}`
or `reward R_{\mathrm{blk}}`.

## Notation Disambiguation

When a revised paragraph connects normalized states with physical quantities,
explicitly state symbol roles. In particular, distinguish background quantities
such as `H_{\mathrm{net}}` from perceived or effective quantities such as
`\hat{H}`. Avoid wording that makes a background hash rate sound like a
DAA-perceived hash rate.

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
