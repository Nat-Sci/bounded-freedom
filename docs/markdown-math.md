# Math in Markdown

Apply this standard whenever you create or edit any Markdown file containing formulas. Verify the actual rendered result in the intended reading surface.

## Choose a rendering target

Record the target surface, renderer and relevant extensions for a document. Markdown math and pipe tables are extensions. Support in a repository page, chat message, source editor, local file preview and export can differ. GitHub documents a MathJax-backed math dialect. A local alternative is Pandoc with `tex_math_dollars` and `pipe_tables`, exporting MathML to a browser with MathML support. [GitHub math syntax](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) · [Pandoc math output](https://pandoc.org/MANUAL.html#math-rendering-in-html)

## Write and preserve the source

- For a verified dollar-delimiter profile, put short inline formulas on one line as `$...$` without whitespace inside the delimiters. Put long equations between separate `$$` lines with blank lines around the block. Bind scripts with braces, as in `H_{i}^{(t)}`. Use the delimiters supported by the chosen parser when using a different profile.
- Keep formulas out of inline code, fenced code and accidental indented code. Inside a list, align continuations with the item's content column and verify the parsed block. Keep table formulas inline. Use a TeX command with the intended mathematical meaning for a vertical bar, such as `\lvert` and `\rvert` for absolute value or `\mid` for a conditional, so a raw pipe cannot split the cell. Shorten long file labels in narrow cells and retain their relative link targets.
- Save UTF-8 and retain literal TeX backslashes in the saved Markdown. When generating it via JSON or a string literal, round-trip the written file. A consumed `\t`, `\b` or `\f` can replace the beginning of `\tau`, `\beta` or `\frac` with a control character. Inspect raw bytes for unexpected tabs, control characters and invisible whitespace, allowing deliberate newlines and marking any intentional indentation.
- Write ordinary prose spaces and Unicode symbols directly. A numeric space reference such as `&#x20;` and its escaped form `&amp;#x20;` have different behavior. In normal CommonMark prose the latter can leave the literal text `&#x20;` after one parse. Preserve intentional literal examples and code. [CommonMark entities and escaping](https://spec.commonmark.org/0.31.2/#entity-and-numeric-character-references)

Use a small representative sample when checking a new surface.

```markdown
In prose, $H_{i}^{(t)}$ has both scripts.

- A list item uses $\tau > 0$.

| Quantity | Formula |
| --- | --- |
| Absolute value | $\lvert x \rvert$ |

$$
H_{i}^{(t+1)} = H_{i}^{(t)} + \frac{u_i}{\tau}.
$$
```

## Verify the render and copy

1. Run the [source scanner](../.agents/skills/cost-efficient-orchestration/scripts/check-markdown-source.py) directly on the saved file. It reports suspect control characters and space entities by line, with exit 1 for findings and exit 2 for unavailable input. Inspect flagged syntax in context. Parse with the intended profile, check that formulas are outside code and table cells line up, and compare equation payloads against the prior version for a formatting-only change.
2. Confirm access to the target preview early. Open the saved document and inspect examples in every used context. Confirm subscripts, superscripts, fractions, operators and block layout against the source. Inspect warnings, literal delimiters, missing commands and clipping. Record the viewer, mode, revision and contexts observed. A source or parser check is a separate result. Mark the intended preview as unverified when it is inaccessible and verify one suitable rendered alternative.
3. For copy defects, compare the saved source, preview text, and a paste into a plain-text scratch buffer. Inspect the HTML clipboard flavor when available. A sequence like `B→C→H&amp;#x20;` can arise in serialization or a later paste step. Use the earliest observed occurrence to locate the fault. Keep the actual UTF-8 arrow and ordinary space in the source when those are the intended characters. Copy from the source when exact TeX is required.

## Fall back when the target lacks math support

Render the same Markdown locally to standalone MathML HTML. Open the result in a MathML-capable browser and verify it visually. A checked PDF is suitable when recipients need a fixed layout. For a plain-text surface, use an exact literal expression in inline code or a fenced `text` block so indices, operators and grouping remain legible. Keep the original equation as the source of truth.

```sh
pandoc --from=markdown+tex_math_dollars+pipe_tables --to=html5 \
  --standalone --mathml --metadata pagetitle='Markdown math preview' \
  --output=preview.html report.md
```

Keep rendering edits within the accepted scientific scope. Model definitions, assumptions and competing mechanisms retain their reviewed terms and status.
