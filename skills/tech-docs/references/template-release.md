# Release note

## Best for

The release note of a version of a product, a firmware, a software or a library: what is new, what changed,
what was corrected, and what the reader must do. Also for a change log sent to a customer as a PDF.

## Header

`title` is the name of the product and `subtitle` is the version in words, such as `Version 2.4.0`. Give
`revision`, `date`, `status` and `author` when the user gives them. `revision` holds the version number alone,
such as `2.4.0`: the cover page and the page headers show it as "Version 2.4.0". `status` is one word, such as
`Released`, `Beta` or `Release candidate`. `author` is the team that releases.

## Structure

1. Two labelled blocks before the first section: `**Summary**`, one paragraph that says what this version
   brings and for whom; `**Highlights**`, a list of the three to five changes that matter most. A reader may
   stop here.
2. `## New`: what did not exist before.
3. `## Changed`: what works in another way than before.
4. `## Fixed`: the faults that were corrected, as a list, or as a table with their reference.
5. `## Known issues`: what is not right yet, and how to work around it when the user says how.
6. `## Compatibility`: with which hardware, versions or files this version works, and what breaks.
7. `## How to update`: the steps, as a numbered list.

Keep only the sections that have something to say, in this order. A release note needs at least two of them.
The sections have no number in this template.

## How to write

- One change per line. Start with the name of the thing in bold, then say what it does for the reader.
- Write the change as the user sees it, not as the code was changed: "The board starts in 0.8 s", not
  "Refactored the init sequence".
- Give the reference of each fault when the user gives one, such as `SB4-212`.
- A change that breaks something goes in `## Compatibility`, with what the reader must do.
- For several versions in one document, make one document per version. It is simpler to send and to read.

## Anti-patterns

- A list of commits or of pull requests copied as it is.
- "Various fixes and improvements", with no detail.
- A change that breaks something, hidden in the middle of a list.
- A known issue that is left out.

## Check list

- [ ] `revision` holds the version number, and `subtitle` says it in words
- [ ] Summary and Highlights are before the first section
- [ ] Each change says what it does for the reader
- [ ] What breaks is in Compatibility
- [ ] No section is empty

## Example

[example-release.md](../assets/example-release.md): The release note of the firmware of a fictional board. Copy it with `td.py new release FOLDER`.
