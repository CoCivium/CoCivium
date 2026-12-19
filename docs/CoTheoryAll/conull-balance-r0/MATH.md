# CoNull balance R0: the math

**Status:** a worked toy model, not a theory of the real vacuum. Its job is to make the CoNull balance hypothesis precise enough to be checked, extended or refuted. Code: [`conull_toy.py`](conull_toy.py) (numpy, scipy, matplotlib; runs in about a second). Results: [`conull_toy_results.json`](conull_toy_results.json). Figure: [`conull_toy_decay.png`](conull_toy_decay.png).

## 1. Model
Two states: $|F\rangle$, the false (metastable) vacuum, and $|T\rangle$, the true (lower) vacuum. A tunnelling amplitude $\Delta$ couples them. Once a bubble of true vacuum forms it expands and never returns, so $|T\rangle$ leaks irreversibly at rate $\gamma$. With a bias $\varepsilon(t)$ between the two states, the effective (non-Hermitian) Hamiltonian is

$$
H(t)=\begin{pmatrix}\tfrac{\varepsilon(t)}{2} & \tfrac{\Delta}{2}\\[2pt] \tfrac{\Delta}{2} & -\tfrac{\varepsilon(t)}{2}-\tfrac{i\gamma}{2}\end{pmatrix},\qquad \hbar=1 .
$$

Two cases:

| Picture | Bias | Meaning |
|---|---|---|
| Legacy | $\varepsilon(t)=\varepsilon_0$ | a fixed, one-way tilt toward the true vacuum |
| CoNull balance | $\varepsilon(t)=A\cos\omega t$ | the tilt and its inversion alternate about a CoNull mean of zero |

## 2. Legacy decay rate
For $\Delta\ll\gamma$ (adiabatic elimination of $|T\rangle$):

$$
\Gamma_{\text{legacy}}\;\approx\;\frac{\Delta^{2}\,\gamma}{\varepsilon_0^{2}+\gamma^{2}/4}\;\xrightarrow{\;\varepsilon_0=0\;}\;\frac{\Delta^{2}}{\gamma}.
$$

## 3. CoNull decay rate
Move to the frame rotating with the drive, $U(t)=\exp\!\big[-\tfrac{i}{2}\sigma_z\!\int_0^t\!\varepsilon\big]$. The coupling picks up the phase $\exp[i(A/\omega)\sin\omega t]=\sum_n J_n(A/\omega)\,e^{in\omega t}$ (Jacobi–Anger). For $\omega\gg\Delta,\gamma$ only the $n=0$ term survives the time average, so

$$
\Delta_{\text{eff}}=\Delta\,J_0\!\left(\frac{A}{\omega}\right),\qquad
\Gamma_{\text{CoNull}}\;\approx\;\frac{\Delta^{2}J_0(A/\omega)^{2}}{\gamma}.
$$

At the zeros of $J_0$ ($A/\omega=2.405,\,5.520,\dots$) the effective tunnelling vanishes and the false vacuum stops decaying to leading order. This is **coherent destruction of tunnelling** (Grossmann, Dittrich, Jung and Hänggi, *Phys. Rev. Lett.* 67, 516, 1991), here applied to an irreversible decay channel.

## 4. Numerical check
Parameters $\Delta=0.05,\ \gamma=1,\ \omega=20$; one-period Floquet propagator, 400 steps per period; rate from the longest-lived Floquet eigenvalue.

| Quantity | Value |
|---|---|
| Legacy rate, untilted | $2.51\times10^{-3}$ (formula: $2.50\times10^{-3}$) |
| CoNull rate at $A/\omega=2.405$ | $1.0\times10^{-6}$ |
| Suppression | about **2,500×** |
| Agreement with $\Delta^2J_0^2/\gamma$ where $|J_0|>0.2$ | within **1%** |

The residual rate at the zero comes from higher-order terms in $\Delta/\omega$.

## 5. What this does and does not show
**Shows:** a state balanced between a tilt and its inversion, oscillating about a null mean, can be far more stable than the same state under a fixed tilt, with a precise, standard, testable formula. This is a legitimate mechanism, not a metaphor.

**Does not show:**
- that the real Higgs vacuum oscillates about a CoNull mean (no field-theory model yet);
- that nature sits at a $J_0$ zero. Suppression is resonant. Averaged over $A/\omega\in[0,8]$ the rate falls only about 5× ($4.8\times10^{-4}$), so a CoNull universe would need a reason to sit near balance. That reason is the open question, and a natural home for CoMetaAttractor+ as a candidate selection principle;
- anything about gravity, bubble walls or Coleman–De Luccia instantons.

## 6. Next steps a physicist would ask for
1. **Field theory:** a scalar potential $V(\phi,t)=V_0(\phi)+\delta(t)\,W(\phi)$ with $\langle\delta\rangle=0$; compute the time-averaged bounce action and show where it diverges.
2. **Origin of the drive:** what physical clock supplies $\omega$, and why it exceeds the tunnelling scale.
3. **Signature:** a vacuum fluctuating about a mean should leave a pattern in the vacuum (dark) energy over cosmic time. State it before the data, so the data can refute it.

## 7. CoPriMath record
Typed with the CoPriMath R0 primitives:

```text
hypothesis CoNullBalance {
  Entity:         VacuumState{F, T}
  Relation:       Tunnel(F -> T, amplitude Delta)
  Boundary:       Irreversible(T, rate gamma)
  Transformation: Bias(t) = A cos(omega t)            # tilt and inversion
  Absence:        CoNull := time_mean(Bias) = 0       # typed null, not "nothing"
  TimeInterval:   period 2*pi/omega << 1/Delta_eff
  Counterfactual: Legacy := Bias(t) = eps0 (fixed)
  Evidence:       numeric(conull_toy.py) agrees with Delta^2 J0(A/omega)^2 / gamma within 1%
  Authority:      none (toy model; no claim about the physical vacuum)
  Consent:        n/a
}
```

Legacy math stays fully readable alongside (sections 1 to 4). CoPriMath adds the typing: what is an entity, what is an absence, what counts as evidence and what is only counterfactual. That typing is what keeps a CoTheoryAll+ claim from being mistaken for a physics result.
