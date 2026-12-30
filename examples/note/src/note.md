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
