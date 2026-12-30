---
template: article
title: The first-order RC high-pass filter
subtitle: Electronics, lesson 7
author: A fictional course
date: 2026-12-30
contents: yes
new_page: yes
---

**Summary**

A capacitor in series and a resistor to ground make a voltage divider that depends on the
frequency. We derive its transfer function, its gain and its phase, and read them on a Bode plot. At the
cut-off frequency $f_\text{c} = 1/(2\pi RC)$ the gain is −3 dB and the output is 45° ahead of the input. The
transfer function has one zero at the origin and one pole at $-1/(RC)$.

## The circuit

A high-pass filter lets the fast changes of a signal through and stops the slow ones. It is the circuit at the
input of an audio amplifier, where it removes the constant voltage of the stage before and keeps the sound. The
simplest one has two parts: a capacitor in series with the signal and a resistor to ground (figure 1).

The idea is simple. A capacitor blocks a constant voltage and lets an alternating one through, the more easily
the higher the frequency. So at a low frequency almost all the input voltage stays across the capacitor, and at
a high frequency almost all of it is across the resistor.

![An RC high-pass filter. The capacitor $C$ is in series with the signal, and the output $v_\text{out}$ is across the resistor $R$. Here $R$ = 10 kΩ and $C$ = 100 nF.](high-pass-circuit.svg)

For a sine input of frequency $f$, with $\omega = 2\pi f$, the impedance of the capacitor is
$Z_C = 1/(\mathrm{j}\omega C)$. The two parts carry the same current, so they make a voltage divider:

$$H(\mathrm{j}\omega) = \frac{V_\text{out}}{V_\text{in}} = \frac{R}{R + Z_C} = \frac{\mathrm{j}\omega RC}{1 + \mathrm{j}\omega RC}$$

The cut-off frequency is the one where $\omega RC = 1$:

$$f_\text{c} = \frac{1}{2\pi RC} = \frac{1}{2\pi \times 10^{4} \times 10^{-7}} \approx 159\ \text{Hz}$$

With $x = f / f_\text{c}$, equation (1) is $H = \mathrm{j}x / (1 + \mathrm{j}x)$.

## Gain and phase

The modulus and the argument of $H$ are

$$\lvert H \rvert = \frac{x}{\sqrt{1 + x^{2}}}, \qquad \arg H = 90° - \arctan x$$

and the gain in decibels is $G = 20 \log_{10} \lvert H \rvert$.

![The Bode plot of the filter, from equation (3). The dashed lines are the asymptotes, and the dotted line is the cut-off frequency.](high-pass-bode.svg)

Table: Three regions of the Bode plot.

| Region | $\lvert H \rvert$ | $G$ | $\arg H$ |
| --- | --- | --- | --- |
| $f \ll f_\text{c}$ | $\approx x$ | $20 \log_{10} x$: +20 dB per decade | $\to 90°$ |
| $f = f_\text{c}$ | $1/\sqrt{2}$ | −3 dB | 45° |
| $f \gg f_\text{c}$ | $\to 1$ | $\to$ 0 dB | $\to 0°$ |

Under the cut-off frequency the gain rises by 20 dB each time the frequency is ten times higher: a signal at
15.9 Hz is ten times smaller at the output. Above the cut-off frequency the filter changes almost nothing. The
phase tells the same story. A slow signal comes out a quarter of a period early, and a fast one comes out as
it went in.

## Phasors at the cut-off frequency

At $f = f_\text{c}$ the two impedances have the same modulus, $\lvert Z_C \rvert = R$, so the two voltages have
the same length. The voltage of a capacitor is 90° behind its current, and the voltage of a resistor is in
phase with it: $V_R$ and $V_C$ are at a right angle (figure 3). Their sum is the input, so

$$\lvert V_R \rvert = \lvert V_C \rvert = \frac{\lvert V_\text{in} \rvert}{\sqrt{2}}$$

![The phasors at $f = f_\text{c}$. The input $V_\text{in}$ is the reference. The dotted lines show that $V_R + V_C = V_\text{in}$.](high-pass-phasors.svg)

## Pole and zero

The transfer function also describes signals that are not sines. For this, we replace $\mathrm{j}\omega$ by
the complex variable $s$. The values of $s$ where $H$ is zero are the zeros, and those where it is infinite are
the poles. Their place in the plane says how the circuit behaves.

With $s = \mathrm{j}\omega$ and $\omega_\text{c} = 1/(RC)$ = 1000 rad/s, equation (1) is

$$H(s) = \frac{s}{s + \omega_\text{c}}$$

It has one zero at $s = 0$ and one pole at $s = -\omega_\text{c}$.

![The pole and the zero of the filter, in radians per second. The zero at the origin removes the constant part of the signal. The pole is in the left half of the plane: the filter is stable.](high-pass-poles.svg)

## Step response

At $t = 0$ the input goes from 0 to a constant voltage $E$. The capacitor has no charge at first, so the whole
step is across the resistor. Then the capacitor charges and the output falls:

$$v_\text{out}(t) = E\,\mathrm{e}^{-t/\tau}, \qquad \tau = RC$$

Here $\tau$ = 10 kΩ × 100 nF = 1 ms. After $5\tau$ = 5 ms, the output is under 1 % of $E$: the filter has removed
the constant part of the signal, as the zero at the origin says.

The time constant and the cut-off frequency say the same thing in two ways: $\tau = 1/\omega_\text{c}$. A
filter with a low cut-off frequency keeps a step for a long time, and a filter with a high one forgets it
fast.

## Formulas to remember

Table: The first-order RC high-pass filter in five lines.

| Quantity | Formula | Here |
| --- | --- | --- |
| Cut-off frequency | $f_\text{c} = 1/(2\pi RC)$ | 159 Hz |
| Gain | $\lvert H\rvert = x/\sqrt{1 + x^2}$, with $x = f/f_\text{c}$ | −3 dB at $f_\text{c}$ |
| Phase | $90° - \arctan x$ | 45° at $f_\text{c}$ |
| Slope under $f_\text{c}$ | +20 dB per decade | |
| Time constant | $\tau = RC$ | 1 ms |

## Exercises

1. Find the gain at 15.9 Hz. *Answer: $x$ = 0.1, so $G \approx$ −20 dB.*
2. Which part do you change to move $f_\text{c}$ to 1.59 kHz? *Answer: $R$ to 1 kΩ, or $C$ to 10 nF.*
3. Where does the pole go if $R$ is two times larger? *Answer: to −500 rad/s.*

4. The input is a step of 5 V. Find the output after 1 ms. *Answer: 5 × e⁻¹ ≈ 1.84 V.*
5. Find the phase at 1.59 kHz. *Answer: $x$ = 10, so the phase is 90° − 84.3° = 5.7°.*
