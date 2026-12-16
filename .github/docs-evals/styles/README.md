# Vale styles

Vale rules for the docs checks. `.vale.ini` at the repository root decides which folders and styles apply.

| Folder | What it holds |
| --- | --- |
| `GitBook/` | Our rules, one `.yml` file per rule. Written by Sarah Dugan from the GitBook style guide, plus `Hype` and the product-name exceptions in `Headings`. |
| `Google/` | [Vale's Google package](https://github.com/errata-ai/Google), unchanged. The GitBook style guide uses the Google developer documentation style guide as its base. |
| `config/vocabularies/GitBook/accept.txt` | Product names and technical terms that pass the spelling check. |

The Google package is committed here because the workflow doesn't run `vale sync`. To update it, add `Packages = Google` to `.vale.ini`, run `vale sync`, remove the line, and commit the changed files in `Google/`.

## Levels

| Level | Meaning | Where it shows |
| --- | --- | --- |
| `error` | The rule has one correct fix. `scripts/apply_fixes.py` can make it. | Annotation on the changed line, and the fixes list in the job summary. |
| `warning` | Flagged for the author. It needs a reworded sentence or a decision. | Annotation on the changed line. |
| `suggestion` | Worth a look, not worth interrupting for. | Job summary only. |

None of these levels fails the check. The levels describe what a fix needs, not how serious a finding is. To make a level fail a job later, see the main README.

## GitBook rules

| Rule | Level | Style guide entry | What it flags |
| --- | --- | --- | --- |
| `GitBook.American` | error | G-35 | Use the American spelling '…', not '…'. |
| `GitBook.Ampersand` | error | G-36 | Use 'and' in body text, not an ampersand. |
| `GitBook.BoldCode` | error | G-48 | Don't apply bold and inline code to the same element. |
| `GitBook.ClickOn` | error | G-7 | Use '…', not '…'. |
| `GitBook.EmDash` | error | G-13 | Put a space on each side of an em dash. |
| `GitBook.Filler` | error | G-5 | Remove '…'. It presumes ease or pads the sentence. |
| `GitBook.Inclusive` | error | G-24 | Use '…', not '…'. |
| `GitBook.PlainWords` | error | G-30 | Use '…', not '…'. |
| `GitBook.Please` | error | G-3 | Don't use 'please' in instructions. |
| `GitBook.Shortcuts` | error | G-44 | Spell out modifier keys instead of using '…'. |
| `GitBook.Terms` | error | G-31 | Use '…', not '…'. |
| `GitBook.TimeAnchored` | error | G-6 | Use '…', not '…'. Time anchors go stale. |
| `GitBook.TimeAnchoredWords` | error | G-6 | Remove '…'. State the fact without the time anchor. |
| `GitBook.WordList` | error | G-4 | Use '…', not '…'. |
| `GitBook.AppLinks` | warning | None yet | Links: use a relative link to the page, not '…'. |
| `GitBook.BareURL` | warning | G-16 | Don't show a bare URL. Use descriptive link text. |
| `GitBook.Contractions` | warning | G-2 | Avoid stacked or non-standard contractions ('…'). |
| `GitBook.Dates` | warning | G-40 | Use 'Month D, YYYY', 24-hour time, and 'percent' ('…'). |
| `GitBook.Directional` | warning | G-23 | Don't point at content with '…'. Name the element or link to the section. |
| `GitBook.Emphasis` | warning | G-50 | Don't underline or combine bold and italic for emphasis. |
| `GitBook.Headings` | warning | G-14 | Use sentence case for the heading '…'. |
| `GitBook.Hints` | warning | None yet | Hint: keep a hint to one or two sentences, with no bold title and no numbered list. |
| `GitBook.Hype` | warning | None yet | Avoid the hype word '…'. Describe what the feature does instead. |
| `GitBook.NavigationPaths` | warning | G-47 | Separate navigation steps with → inside one bold span. |
| `GitBook.NoteThat` | warning | G-29 | Don't write '…'. Use a hint block or rephrase. |
| `GitBook.Secrets` | warning | G-51 | '…' looks like a real credential or address. Use an obviously fake placeholder. |
| `GitBook.VagueHeadings` | warning | None yet | '…' is a vague heading. Name the topic, question, or task. |
| `GitBook.FillerMaybe` | suggestion | G-5 | Check '…'. Remove it if it only reassures the reader. |
| `GitBook.Numbers` | suggestion | G-12 | Spell out zero through nine in prose ('…'). |
| `GitBook.PlainWordsMaybe` | suggestion | G-30 | Check '…'. Prefer the plain word where it reads naturally. |
| `GitBook.Quotes` | suggestion | G-32 | Use curly quotes and apostrophes in prose. |
| `GitBook.Ranges` | suggestion | G-37 | Use an en dash for a number or date range ('…'). |
| `GitBook.Should` | suggestion | G-28 | In an instruction, replace 'should' with 'must' (required) or 'We recommend' (advisory). |
| `GitBook.Users` | suggestion | G-27 | Don't call readers '…'. Use 'you' or a role, unless you mean the reader's own end users. |
| `GitBook.WeYou` | suggestion | G-26 | Don't mix 'we' and 'you' as subjects in one sentence. |

`…` stands for the matched text. Google rules are set to a level in `.vale.ini`, with a comment on the style guide entry each one matches. The rules where GitBook differs from Google are off: spaced em dashes, "we", 24-hour time and Google's heading rule.

Three entries of the style guide's G-31 are left out of `GitBook.Terms` because they would flag correct text: "GitBook MCP", "pull request" or "PR", and "Ask AI". Add them back once the style guide changes.

## Rules that have an automatic fix

`apply_fixes.py` acts only on `error`-level rules in the `GitBook` style. A new `error` rule needs a matching entry in that script, or its alerts are listed as left for a person. See "Add a rule" in the main README.
