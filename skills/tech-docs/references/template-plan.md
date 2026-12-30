# Test plan

## Best for

A test plan, a test procedure or a qualification plan: what will be tested, with what, step by step, and
what must be seen to pass. It is written before the test, and the tester prints it and fills it in. For the
results after the test, take `report`.

## Header

Give `number`, `revision`, `date`, `status` and `author`. `author` is who prepares the plan: the first page
says "Prepared by". `status` says if the plan can be run, such as `Approved` or `For review`.

## Structure

1. Two labelled blocks before the first section: `**Purpose**`, one paragraph with what is qualified and
   which requirements the plan covers; `**Pass criteria**`, a list of the rules that decide the result.
2. `## Items under test`: the hardware and the software, with their versions, as a table.
3. `## Equipment`: the instruments and their accuracy, as a table.
4. `## Conditions`: the temperature, the supply, and what to do before each test case.
5. `## Test cases`: one `###` title per test case, with its name and what it does, such as
   `### TC-01 Start time`. Under it: one line with the requirement that it covers, then a table with the
   columns Step, Action, Expected, Measured, Result. Leave the cells of Measured and Result empty.
6. `## Traceability`: a table Requirement, Text, Test case.
7. `## Sign-off`: a table Role, Name, Date, Signature, with empty cells.

## How to write

- One action per step, and it starts with a verb.
- Each Expected cell has a value and a limit that an instrument can read: "4 mA at most".
- A row with an empty last cell is printed taller, so that the tester can write in it.
- Give each test case a short name and keep it: the report refers to `TC-02` with the same name.
- Do not write a result in a plan. A measured value goes in a `report`.

## Anti-patterns

- "Check that the board works": no value, no limit.
- A step that needs a choice of the tester.
- A requirement with no test case, or a test case with no requirement.
- An instrument with no accuracy.

## Check list

- [ ] Purpose and Pass criteria are before the first section
- [ ] Each test case is a `###` title with its name
- [ ] Each step has an action and an expected value
- [ ] The cells of Measured and Result are empty
- [ ] Each requirement of the Traceability table has a test case

## Example

[example-plan.md](../assets/example-plan.md): The qualification plan of the firmware of a fictional board. Copy it with `td.py new plan FOLDER`.
