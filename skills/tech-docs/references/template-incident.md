# Incident report

## Best for

An incident report, a post-mortem, a root cause analysis or an 8D report: after a failure in the field, a
return of a customer, a fault in production or an outage. What happened, why, and what changes so that it
does not happen again.

## Header

Give `number`, `date`, `status` and `author`. `title` says the fault as the user saw it. `status` says where
the work is, such as `Open`, `Corrected` or `Closed`. `author` is who writes the report: the first page says
"Written by".

## Structure

1. Two labelled blocks before the first section: `**Summary**`, one paragraph with what happened, the
   cause, and what was done; `**Impact**`, a list with numbers: how many units or users, for how long.
2. `## Timeline`: a table Date and time, Event, from the first sign to the end.
3. `## Detection`: who found the fault, after how long, and why not sooner.
4. `## Root cause`: a numbered list where each line answers "why?" for the line before, down to the cause
   that an action can remove. Then one sentence that names the root cause.
5. `## Correction`: what stopped the incident, and what corrects the cause.
6. `## Actions`: a table with a short name such as `A-01` in the first column, then What, Owner, Due, Status.
7. `## Lessons`: a short list of the rules that the team keeps.

## How to write

- Write facts with their time and their source. Say "we do not know" when it is so.
- Name a cause, not a person: "the wait had no time limit", not "the developer forgot".
- Keep the cause and the correction apart. The cause is in Root cause, what changes is in Actions.
- Each action has one owner and one date. Its status is one word: `Open` or `Done`.
- The text refers to an action by its name, such as `A-02`.

## Anti-patterns

- "Human error" as a root cause: ask why once more.
- An action with no owner or no date, or "be more careful".
- An impact with no number.
- A timeline written from memory, with no time.

## Check list

- [ ] Summary and Impact are before the first section
- [ ] The impact has numbers
- [ ] The root cause is a cause that an action removes
- [ ] Each action has an owner, a date and a status
- [ ] No person is blamed

## Example

[example-incident.md](../assets/example-incident.md): A fault in the field on fictional boards, with its cause and its actions. Copy it with `td.py new incident FOLDER`.
