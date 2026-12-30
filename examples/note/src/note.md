---
template: note
title: Reliable reminders by SMS for late loans
number: DN-031
author: Backend team
to: Library software team, operations
date: 2026-12-02
status: Proposal, for review
contents: yes
new_page: yes
---

**Summary**

The loan service sends an email when a loan is late. This note adds a reminder by SMS behind
the existing interface, with no change to the code that decides who gets a reminder. A failed send is tried
again with a delay that doubles each time. With three retries and a gateway that fails one send in ten, one
reminder in ten thousand is lost, and a member waits 14 s at most.

**Decisions**

- Reminder by SMS for a late loan, behind the interface `Notifier`
- No change to the code that decides who gets a reminder
- Email as before for a member without a phone number
- Three retries, with a wait that doubles from 2 s
- One reminder lost in ten thousand, 14 s of wait at most
- One new column in the database, no new machine
- Released as `v2.0`

## Classes

`LoanService` knows the interface `Notifier` only (figure 1). The new class `SmsNotifier` implements it, as
`EmailNotifier` does, so a setting chooses the notifier and nothing else changes.

![The classes of the notifications. `LoanService.remindLate()` finds the late loans and calls `send` for each member.](notifier-classes.svg)

## Retries

`SmsNotifier` tries a failed send again, at most $n$ = `retries` times. Before retry $k$ it waits

$$d_k = d_0\,2^{\,k-1}, \qquad k = 1, \dots, n$$

with $d_0$ = 2 s. The longest wait before the notifier gives up is the sum of a geometric series:

$$D_n = \sum_{k=1}^{n} d_k = d_0\,(2^n - 1)$$

Let $p$ be the probability that one send fails, and take the $n + 1$ attempts as independent. The reminder is
lost when they all fail:

$$P_\text{lost} = p^{\,n+1}$$

Table: Longest wait and probability of a lost reminder for $d_0$ = 2 s and $p$ = 0.1, from equations (2) and (3). The note chooses $n$ = 3.

| $n$ | $D_n$ (s) | $P_\text{lost}$ |
| --- | --- | --- |
| 0 | 0 | $10^{-1}$ |
| 1 | 2 | $10^{-2}$ |
| 2 | 6 | $10^{-3}$ |
| 3 | 14 | $10^{-4}$ |

## Data model

![The tables of the loans. PK is a primary key and FK is a foreign key. A loan refers to one member and to one book, and a member or a book can have several loans.](data-model.svg)

The column `phone` of `member` is new. A member without a phone number gets an email, as before. A loan is late
when its column `due` is before today: `remindLate()` reads the late loans with one query on `loan`, so its cost
grows as the number of late loans, not as the number of members.

## Deployment

![The machines. The reminder job runs on the application server, once a day, and calls `LoanService.remindLate()`. No new machine is needed.](deployment.svg)

## Branch and release

![The work is on the branch `feature/sms`. It is merged in `main` after a review, and the release is the tag `v2.0`.](sms-branch.svg)

## Tests

Table: The tests of the feature. Each one replaces the gateway with a double that fails on demand.

| Test | Gateway | Expected result |
| --- | --- | --- |
| `test_sms_sent` | Never fails | One SMS for a late loan of a member with a phone number |
| `test_sms_retry` | Fails two times | Three attempts, with waits of 2 s and 4 s, then success |
| `test_sms_lost` | Always fails | Four attempts, then `send` returns false after 14 s |
| `test_email_fallback` | Not called | An email for a member without a phone number |

## Alternatives

Table: The ways to remind a member that were compared.

| Way | For | Against | Kept |
| --- | --- | --- | --- |
| Email only, as today | No work, no cost | Many members do not read it in time | No |
| SMS behind `Notifier` | Read fast, small change, email still there | A cost for each message | Yes |
| Notification of a phone application | No cost for each message | There is no phone application | No |
| Letter by post | Reaches every member | Slow, and the highest cost | No |

## Risks

Table: Risks and what limits them.

| Risk | Effect | What limits it |
| --- | --- | --- |
| The gateway is down for a long time | Reminders by SMS are lost | Four attempts, then a line in the log, and the email of the next day |
| A phone number is wrong | The reminder goes to another person | The message has no name and no title of a book |
| A member gets the same reminder twice | Annoyance | One reminder per loan and per day, checked in the database |
| The cost grows | A higher bill | One SMS per member and per day at most, for all the late loans |

## Plan

1. Review of this note by the library software team and by operations.
2. Merge of `feature/sms` in `main`, with the tests of table 2.
3. One week on the test server, with the gateway of the provider in test mode.
4. Release of `v2.0`, with the SMS off by default.
5. SMS on for one library, then for all after two weeks without a lost reminder.
