# CoNull balance R0: the math

**Status:** a worked toy model of a known mechanism, not a theory of the real vacuum. Its job is to make one part of the CoNull balance hypothesis precise enough to check, extend or refute. Code: [`conull_toy.py`](conull_toy.py) (numpy, scipy, matplotlib; runs in about a second). Results: [`conull_toy_results.json`](conull_toy_results.json). Figure: [`conull_toy_decay.png`](conull_toy_decay.png). Reviewed by an independent physics reviewer before release; corrections applied.

## 1. Model
Two states: $|F\rangle$, the false (metastable) vacuum, and $|T\rangle$, the true (lower) vacuum. A tunnelling amplitude $\Delta$ couples them. A bubble of true vacuum never returns, so $|T\rangle$ leaks irreversibly at rate $\gamma$. With a bias $\varepsilon(t)$ between the states, the effective non-Hermitian Hamiltonian ($\hbar=1$) is

$$
H(t)=\begin{pmatrix}\tfrac{\varepsilon(t)}{2} & \tfrac{\Delta}{2}\\[2pt] \tfrac{\Delta}{2} & -\tfrac{\varepsilon(t)}{2}-\tfrac{i\gamma}{2}\end{pmatrix}.
$$

| Case | Bias | Meaning |
|---|---|---|
| Static | $\varepsilon(t)=\varepsilon_0$ | a fixed detuning (its sign is irrelevant; any $\varepsilon_0\neq0$ also suppresses decay) |
| CoNull balance | $\varepsilon(t)=A\cos\omega t$ | a tilt and its inversion alternating about a CoNull mean of zero |

## 2. Static decay rate
For $\Delta\ll\gamma$ (adiabatic elimination of $|T\rangle$):

$$
\Gamma_{\text{static}}\;\approx\;\frac{\Delta^{2}\gamma}{4\varepsilon_0^{2}+\gamma^{2}}\;\xrightarrow{\;\varepsilon_0=0\;}\;\frac{\Delta^{2}}{\gamma}.
$$

## 3. CoNull decay rate
In the frame rotating with the drive, $U(t)=\exp\!\big[-\tfrac{i}{2}\sigma_z\!\int_0^t\!\varepsilon\big]$, the coupling picks up $\exp[i(A/\omega)\sin\omega t]=\sum_n J_n(A/\omega)\,e^{in\omega t}$ (Jacobi–Anger). Each sideband $n$ is a decay channel detuned by $n\omega$, giving (for $\omega\gg\Delta$, $\Delta\ll\gamma$)

$$
\Gamma_{\text{CoNull}}\;\approx\;\sum_{n}\frac{\Delta^{2}J_n(A/\omega)^{2}\,\gamma}{4n^{2}\omega^{2}+\gamma^{2}}
\;\approx\;\frac{\Delta^{2}J_0(A/\omega)^{2}}{\gamma}\quad(\text{leading } n=0 \text{ term, valid when } \gamma\ll\omega).
$$

At the zeros of $J_0$ ($A/\omega=2.405,\,5.520,\dots$) the leading term vanishes and only the detuned sidebands remain, suppressed by $(\gamma/\omega)^2$. This is **coherent destruction of tunnelling** (Grossmann, Dittrich, Jung and Hänggi, *Phys. Rev. Lett.* 67, 516 (1991); analytic two-level form: Grossmann and Hänggi, *Europhys. Lett.* 18, 571 (1992)). Controlling decay by driving or modulation is itself established: dynamic localisation (Dunlap and Kenkre, *Phys. Rev. B* 34, 3625 (1986)) and Kofman and Kurizki, *Nature* 405, 546 (2000).

## 4. Numerical check
Parameters $\Delta=0.05,\ \gamma=1,\ \omega=20$; one-period Floquet propagator, 400 steps per period (1,600 steps changes the result by about $10^{-5}$ relative); rate $=-2\ln|\lambda_{\max}|/T$.

| Quantity | Value |
|---|---|
| Static rate, zero bias | $2.51\times10^{-3}$ (formula $\Delta^2/\gamma=2.50\times10^{-3}$) |
| Static rate, $\varepsilon_0=2$ | $1.47\times10^{-4}$ (formula agrees) |
| CoNull rate at $A/\omega=2.405$ | $1.0\times10^{-6}$ |
| Suppression relative to zero bias | about **2,500×** |
| Agreement with the full sideband sum | within **0.25%** everywhere, including the zeros |
| Agreement with the leading $J_0$ term, where $|J_0|>0.2$ | within 1% |
| Static rate, large detuning $\varepsilon_0=50$ | $2.5\times10^{-7}$ (lower than the CoNull minimum) |

## 5. What this does and does not show
**Shows:** a two-state system whose tilt and its inversion alternate about a null mean can decay far more slowly than the same system at zero bias (about 2,500×), at specific drive strengths, with a standard closed-form result.

**Does not show:**
- **That driving is uniquely stabilising.** A large static detuning suppresses decay comparably in this model. Nor is a zero mean essential: with $\varepsilon=\varepsilon_0+A\cos\omega t$, suppression comes from $J_n(A/\omega)$ at whichever sideband is resonant. This weakens any direct link to a "CoNull mean".
- **Anything about the real vacuum.** Higgs vacuum decay is a field-theory bounce into a continuum (Coleman and De Luccia, *Phys. Rev. D* 21, 3305 (1980)), not tunnelling between two discrete levels; the two-state model is an analogy. A periodic drive also pumps energy in, which a real vacuum model would have to account for.
- **That nature sits at a balance point.** Suppression is resonant. Averaged over $A/\omega\in[0,8]$ the rate falls only about 5× ($4.8\times10^{-4}$), so a CoNull universe would need a reason to sit near balance. That reason is the open question, and a candidate role for CoMetaAttractor+ as a selection principle.
- **The observer-frame and CoTrinity parts** of the README (§2) are not addressed by this math at all.

## 6. Next steps a physicist would ask for
1. **Field theory:** a scalar potential $V(\phi,t)=V_0(\phi)+\delta(t)\,W(\phi)$ with $\langle\delta\rangle=0$; compute the time-averaged bounce action, including energy injected by the modulation.
2. **Origin of the drive:** what physical clock supplies $\omega$, and why $\omega$ exceeds the tunnelling scale.
3. **Signature:** a vacuum fluctuating about a mean should leave a pattern in vacuum (dark) energy over cosmic time. State it before the data.

## 7. CoPriMath record

```text
hypothesis CoNullBalance_toy {
  Entity:         VacuumState{F, T}
  Relation:       Tunnel(F -> T, amplitude Delta)
  Boundary:       Irreversible(T, rate gamma)
  Transformation: Bias(t) = A cos(omega t)              # tilt and inversion
  Absence:        CoNull := time_mean(Bias) = 0         # typed null, not "nothing"
  TimeInterval:   period 2*pi/omega << 1/Delta, 1/gamma # regime of validity
  Counterfactual: Static := Bias(t) = eps0              # also suppresses decay at large eps0
  Evidence:       numeric(conull_toy.py) matches sum_n Delta^2 J_n^2 gamma/(4 n^2 omega^2 + gamma^2) within 0.25%
  Authority:      none (toy model of a known mechanism; no claim about the physical vacuum)
}
```

Legacy math stays fully readable alongside (sections 1 to 4). CoPriMath adds the typing: what is an entity, what is an absence, what is only counterfactual, and what counts as evidence. That typing is what keeps a CoTheoryAll+ idea from being mistaken for a physics result.

## References
- Coleman, S. and De Luccia, F. (1980). Gravitational effects on and of vacuum decay. *Phys. Rev. D* 21, 3305.
- Degrassi, G. et al. (2012). Higgs mass and vacuum stability in the Standard Model at NNLO. *JHEP* 08, 098.
- Buttazzo, D. et al. (2013). Investigating the near-criticality of the Higgs boson. *JHEP* 12, 089.
- Andreassen, A., Frost, W. and Schwartz, M. D. (2018). Scale-invariant instantons and the complete lifetime of the Standard Model. *Phys. Rev. D* 97, 056006.
- Dunlap, D. H. and Kenkre, V. M. (1986). Dynamic localization of a charged particle moving under the influence of an electric field. *Phys. Rev. B* 34, 3625.
- Grossmann, F., Dittrich, T., Jung, P. and Hänggi, P. (1991). Coherent destruction of tunneling. *Phys. Rev. Lett.* 67, 516.
- Grossmann, F. and Hänggi, P. (1992). Localization in a driven two-level dynamics. *Europhys. Lett.* 18, 571.
- Kofman, A. G. and Kurizki, G. (2000). Acceleration of quantum decay processes by frequent observations. *Nature* 405, 546.
