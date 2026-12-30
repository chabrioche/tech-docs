# Test report

## Best for

A test report or a measurement report: what was measured, how, and whether it passes.

## Header

Give `number`, `revision`, `date`, `status` and `author`. `status` is the result in one word, such as `Passed` or `Failed`. `author` is who ran the test.

## Structure

1. Two labelled blocks before the first section: `**Summary**`, one paragraph with what was tested and the
   result; `**Conclusion**`, a list of the facts that support it. A reader may stop here.
2. `## Setup`: where, when, with which instruments and their accuracy.
3. `## Method`: the steps of the test, and the condition to pass, as an equation.
4. `## Results`: figures, then one table with the columns Test, Measured, Limit, Result.
5. `## Limits of this report`: what was not tested.

## How to write

- A cell of a table that holds only `Pass` or `Fail` stands out in the PDF. Write these two words and nothing
  else in the Result column.
- Every measured value has its unit and its limit next to it.
- Give the accuracy of each instrument: a result closer to its limit than this accuracy does not pass.
- Say what the test does not show. One board is not a lot, and 23 °C is not every temperature.

## Anti-patterns

- A conclusion that the results do not support.
- "OK" or a tick in place of the value.
- A result without its limit.
- A failed test that is left out of the table.

## Check list

- [ ] `status` says the result
- [ ] Summary and Conclusion are before the first section
- [ ] The table of results has the measured value, the limit and Pass or Fail
- [ ] The limits of the report are said

## Example

[example-report.md](../assets/example-report.md): The production test of a lot of fictional boards. Copy it with `td.py new report FILE.md`.
