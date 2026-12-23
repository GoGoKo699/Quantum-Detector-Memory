# Simultaneous calibration of all Pauli contrasts

Does the same memory coefficient control calibration when different detector settings have different unknown imperfections? A single scalar no longer describes the device. Each setting has an independent unknown contrast, and a probe cannot be chosen after learning the current setting. The exact local information budget and the global average squared-error order can both be determined.

## Model and results

Use the same delayed disclosure, destructive output, trusted controls, fresh calls, complete records and retained dimension at most $`r`$ as in the [scalar model](model.md). Put $`d=2^n`$, $`M=d^2-1`$ and $`c_r=(dr-1)/M`$. Replace the common contrast by a vector $`\boldsymbol\theta=(\theta_P)_{P\ne I}\in(-1,1)^M`$. The effects are

```math
E_{P,s}(\boldsymbol\theta)=\frac{I+s\theta_P P}{2M}.
```

The label remains uniform, independent of both the input and the parameters. Every invocation draws it afresh. This model is not an unknown Pauli direction, a returned quantum channel or general POVM tomography: the entire set of Pauli axes and the uniform setting law are stipulated, and only their individual noisy-sign contrasts are unknown.

Let $`J^{(N)}`$ be the SLD Fisher matrix of the complete output of any allowed protocol making at most $`N`$ calls. Then at every interior vector,

```math
\boxed{\sum_P(1-\theta_P^2)J_{PP}^{(N)}
\leq Nc_r.}
```

A single parameter-independent randomized experiment attains equality, distributes the information equally in the normalized coordinates and has a classical Fisher matrix

```math
J_{PQ}^{(N)}=
\begin{cases}
Nc_r/[M(1-\theta_P^2)],&P=Q,\\
0,&P\ne Q.
\end{cases}
```

This solves a symmetric local resource-allocation problem; it does not assert a matrix upper bound by this particular diagonal optimum for every design.

For a global guarantee, take $`0\lt a_0\leq1/2`$, and define the worst-case **average per-coordinate** squared-error risk by

```math
R_N^{\rm vec}(a_0;d,r)=
\inf_{\mathsf A,\widehat{\boldsymbol\theta}}
\sup_{\boldsymbol\theta\in[-a_0,a_0]^M}
\frac1M\sum_P\mathbb E_{\boldsymbol\theta}
(\widehat\theta_P-\theta_P)^2.
```

For every integer $`N\geq1`$,

```math
\boxed{
\frac{\ln 2}{40}\min\left\{a_0^2,\frac{M}{Nc_r}\right\}
\leq R_N^{\rm vec}(a_0;d,r)
\leq\min\left\{a_0^2,\frac{M}{Nc_r}\right\}.
}
```

The constants are universal and are not claimed optimal. All estimators, including biased estimators, and fully coherent adaptive protocols obey the lower bound. Relative to learning one common contrast, the factor $`M`$ is the cost of resolving all the independent coordinates at fixed average squared accuracy.

## Information budget for coherent adaptive reuse

At an interior point, a real direction $`u=(u_P)_P`$ has SLD information $`u^{\mathsf T}Ju`$. For a particular incoming state, define $`\sigma=\mathrm{Tr}_S\rho`$ and $`B_P=\mathrm{Tr}_S[(P\otimes I)\rho]`$. Write

```math
b_P(\rho)=\frac{g_\sigma(B_P,B_P)}{M}.
```

The [operator-variance increment](fisher_information.md#the-all-contrast-increment-by-operator-variance) yields, direction by direction,

```math
u^{\mathsf T}(J_{\rm out}-J_{\rm in})u
\leq\sum_P\frac{u_P^2 b_P(\rho)}{1-\theta_P^2}.
```

The input state is the same at the operating point for each direction, although its derivative varies with direction. Its fixed-input zero-contrast Fisher information bounds the sum of these nonnegative coefficients:

```math
\sum_P b_P(\rho)=F_\rho(0)\leq c_r.
```

Taking the coordinate directions and summing their inequalities with weights $`1-\theta_P^2`$ proves that the weighted trace increases by at most $`c_r`$ on a call. Existing classical history contributes its own Fisher matrix; conditional quantum contributions average over that history, so the same increment bound applies. Parameter-independent channels do not increase directional SLD information. Starting from a parameter-independent state, induction gives the claimed total budget. No requirement of independent probe preparation is imposed on the converse.

The support convention is that of the [scalar Fisher proof](fisher_information.md#interior-support-and-postselection). In the vector model each call can sample an independent vector of signs with component means $`\theta_P`$, then run the corresponding endpoint detector. Every endpoint-vector weight is strictly positive in the interior, so finite adaptive mixtures have fixed support there. This also controls conditional branches in a common dominating classical measure.

## Attainment with randomized reference correlations

Take the uniform rank-$`r`$ [computational-subset state](attaining_protocol.md#construction-for-arbitrary-r) with Schmidt isometry $`V_C`$. Before the detector acts, draw a uniformly random Clifford $`U`$ on the probe, apply it to the probe only and record its classical label. After the detector discloses $`P`$, measure

```math
Q_{U,P}=(V_C^\dagger U^\dagger P U V_C)^{\mathsf T}
```

on the retained register. Clifford conjugation maps Hermitian Paulis to Hermitian Paulis up to sign, so the spectrum is in $`\{-1,0,+1\}`$ just as in the scalar construction. If the measured eigenvalue is zero, report an erasure; for eigenvalue $`t\in\{-1,+1\}`$, report $`y=st`$. Keep the actual detector label $`P`$. Given $`U,P`$, the informative fraction is

```math
\ell_{U,P}=\frac1r\mathrm{Tr}(Q_{U,P}^2).
```

It is independent of $`\boldsymbol\theta`$; conditional on being informative, the sign has mean $`\theta_P`$. Clifford transitivity on the nonidentity Paulis, modulo sign, and the Pauli-compression identity give

```math
\mathbb E_U\ell_{U,P}
=\frac1{Mr}\sum_{Q\ne I}\mathrm{Tr}[(V_C^\dagger QV_C)^2]
=c_r
```

for each original label $`P`$. Thus each call has probability $`c_r/M`$ of producing an informative sign for any specified coordinate, with joint law

```math
\Pr(P,\mathrm{info},y)=\frac{c_r}{2M}(1+y\theta_P),
\qquad
\Pr(P,\mathrm{erasure})=\frac{1-c_r}{M}.
```

The omitted finer records, conditional on these data, have distributions independent of the unknown parameters for this experiment. Its observed classical Fisher matrix is diagonal with entries $`c_r/[M(1-\theta_P^2)]`$. Repeating independently gives the asserted matrix, attaining the weighted trace bound. The maximally equal normalized information allocation works for every vector without knowing its values.

For example, with no retained qubit and a one-qubit probe, the three settings are X, Y and Z. A randomly chosen Pauli eigenstate matches the privately chosen setting with probability one third. Any given coordinate therefore has an informative sign with probability one ninth. One retained Bell-pair reference instead makes every call informative for the disclosed setting.

For $`r=2^k`$, the initial probe uses $`k`$ Bell pairs and $`n-k`$ fixed qubits. The Clifford is a known circuit on the probe and its label is classical. After disclosure, its conjugated Pauli is computed classically, and the reference measurement uses local Pauli factors with the known transpose correction. These controls add known gate and classical work, not retained quantum dimension. The arbitrary integer-$`r`$ existence construction retains the same preparation qualifications as the scalar one.

### Local normalized precision

For a classical estimator locally unbiased at the operating point, its attainable classical information matrix is bounded by the SLD matrix. If its Fisher matrix is singular it cannot estimate all directions with finite locally unbiased covariance. Otherwise, rescale the information by diagonal entries $`\sqrt{1-\theta_P^2}`$ on both sides. The trace of this positive matrix is at most $`Nc_r`$, so Cauchy–Schwarz on its eigenvalues and the classical Cramér–Rao inequality imply

```math
\sum_P\frac{\mathrm{Var}(\widehat\theta_P)}{1-\theta_P^2}
\geq\frac{M^2}{Nc_r}.
```

The balanced classical experiment attains the information budget with a diagonal, compatible record. At a nominal operating point its classical score estimator attains the local covariance bound there; the independent sample means of informative signs for each setting approach it asymptotically at fixed $`d,r`$. This is a local statement, not a finite-sample unbiased estimator that attains this covariance uniformly at every unknown vector.

## Global squared-error construction

For the independent balanced experiment define $`X_{i,P}`$ to be zero unless call $`i`$ produces an informative sign $`y_i`$ for label $`P`$, in which case set it to $`(M/c_r)y_i`$. Then

```math
\mathbb E X_{i,P}=\theta_P,
\qquad
\mathbb E X_{i,P}^2=\frac{M}{c_r}.
```

The sample mean of $`X_{i,P}`$ has variance at most $`M/(Nc_r)`$. Clip it to the promised interval, or use the zero estimator when $`a_0^2\leq M/(Nc_r)`$. Both strategies count every query, including settings that do not supply the requested sign. This proves the global upper bound for the average per-coordinate risk without knowing the parameters.

## Global bound against arbitrary protocols

Let $`h(x)`$ be the [biased-sign relative entropy](relative_entropy.md) against a fair sign, in natural logarithms. It is even, and for $`|x|\leq1/2`$ its positive series gives $`h(x)\leq x^2`$ (the series is bounded by $`x^2/[2(1-x^2)]`$).

For a fixed input and any vector with every magnitude equal to $`a\leq1/2`$, the [reverse-test proof](relative_entropy.md#pure-inputs-and-pauli-compression) applies label by label. For a pure input of Schmidt rank $`q\leq r`$, memory marginal $`\sigma`$ and Pauli compressions $`Q_P`$, it gives

```math
\begin{aligned}
D(\tau_{\boldsymbol\theta}(\rho)\Vert\tau_{\boldsymbol0}(\rho))
&\leq\frac1M\sum_P\mathrm{Tr}[\sigma h(\theta_P Q_P)]\\
&\leq\frac{h(a)}M\sum_P\mathrm{Tr}(\sigma Q_P^2)
\leq c_r h(a).
\end{aligned}
```

The second line uses equal magnitudes, functional calculus for the same scalar inequality, and Pauli completeness. Joint convexity extends the result to all mixed inputs. At the all-zero reference vector the detector still returns a uniform classical record and leaves the memory marginal intact. The [exact replacer identity](adaptive_calibration.md#exact-amortization-against-zero) therefore bounds the excess relative entropy over any incoming two-hypothesis state pair by $`c_rh(a)`$. Telescoping, including conditional classical histories, gives

```math
D(\omega_{\boldsymbol\theta}^{(N)}\Vert\omega_{\boldsymbol0}^{(N)})
\leq Nc_rh(a).
```

Introduce a uniform independent sign vector $`S\in\{-1,+1\}^M`$ and take $`\theta_P=aS_P`$. Denote the final estimator's complete classical data by $`Y`$. Classical data processing and the information identity

```math
I(S;Y)\leq
\mathbb E_S D(p_{Y|S}\Vert p_{Y|\boldsymbol\theta=0})
\leq Nc_r a^2
```

hold for every protocol. The first inequality subtracts the nonnegative divergence from the mixture of the conditional laws to the zero-reference law. Choose

```math
a^2=\min\left\{a_0^2,\frac{M\ln 2}{4Nc_r}\right\}.
```

It follows that $`H(S|Y)\geq (3/4)M\ln 2`$. Let $`e_P`$ be the error probability when deciding the sign of coordinate $`P`$ from the estimator, with a fixed tie rule. Binary entropy $`h_{\rm b}(e)=-e\ln e-(1-e)\ln(1-e)`$ bounds each conditional entropy $`H(S_P|Y)`$ by $`h_{\rm b}(e_P)`$: conditioned on the data, the sign is determined by its error bit and the chosen sign decision. Conditional subadditivity and concavity give

```math
\frac34\ln2\leq\frac1M H(S|Y)
\leq h_{\rm b}\left(\frac1M\sum_P e_P\right).
```

Since the binary entropy at error $`1/10`$ is strictly below $`(3/4)\ln 2`$, the average error probability is at least $`1/10`$. A wrong sign costs squared error at least $`a^2`$, including a zero estimate under an adverse tie. The worst-case risk dominates this prior average and is therefore at least $`a^2/10`$. With the chosen amplitude this proves the stated lower bound.

## Scope of the comparison

The exact Fisher result concerns interior contrasts and the global result concerns average squared error on the specified cube. A [single confidence guarantee for all settings](vector_confidence.md) costs an additional factor of order $`\log(M/\delta)`$ relative to root-mean-square accuracy at the same tolerance, even under coherent adaptation. Its converse compares sources that differ in one coordinate while sharing the information budget across all such comparisons. The [nonuniform setting theorem](setting_rates.md) shows how the assignment of rare labels changes the cost. Fixed-shot binary sign decisions are also different; the [scalar example](finite_shot_decisions.md) already shows why exact Fisher optimality alone does not decide every testing loss.

[Interpretation](interpretation.md) · [Fisher proof](fisher_information.md) · [Related work](../references/RELATED_WORK.md) · [Verification](../verification/README.md)
