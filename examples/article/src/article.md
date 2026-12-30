---
template: article
title: The first-order RC high-pass filter
subtitle: Electronics, lesson 7
author: A fictional course
date: 2026-12-30
---

**Summary**

A capacitor in series and a resistor to ground make a voltage divider that depends on the
frequency. We derive its transfer function, its gain and its phase, and read them on a Bode plot. At the
cut-off frequency $f_\text{c} = 1/(2\pi RC)$ the gain is −3 dB and the output is 45° ahead of the input. The
transfer function has one zero at the origin and one pole at $-1/(RC)$.

## The circuit

![An RC high-pass filter. The capacitor $C$ is in series with the signal, and the output $v_\text{out}$ is across the resistor $R$. Here $R$ = 10 kΩ and $C$ = 100 nF.](example-article-high-pass-circuit.svg)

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

![The Bode plot of the filter, from equation (3). The dashed lines are the asymptotes, and the dotted line is the cut-off frequency.](example-article-high-pass-bode.svg)

Table: Three regions of the Bode plot.

| Region | $\lvert H \rvert$ | $G$ | $\arg H$ |
| --- | --- | --- | --- |
| $f \ll f_\text{c}$ | $\approx x$ | $20 \log_{10} x$: +20 dB per decade | $\to 90°$ |
| $f = f_\text{c}$ | $1/\sqrt{2}$ | −3 dB | 45° |
| $f \gg f_\text{c}$ | $\to 1$ | $\to$ 0 dB | $\to 0°$ |
