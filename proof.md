# How many stable ice climates can coexist?

**Xinglang Zhang and Zhiqing Cui** \hfill Partial results for review

Use latitude $\phi\in[-\pi/2,\pi/2]$, $w=\cos\phi$, and the exact normalized annual insolation for obliquity $0<\beta<\pi/2$:
$$
 S(\phi)=\frac{2}{\pi^2}\int_0^{2\pi}
 \sqrt{1-(\cos\phi\sin\beta\cos\gamma-\sin\phi\cos\beta)^2}
 \,d\gamma .
$$
Let $0<c<1$ be the ratio of absorbed fractions for ice and open water, $h>0$ the threshold and $d>0$ the diffusion length. A stationary zonal temperature satisfies
$$
 \mathcal L_0 U:=-\frac{d^2}{w}(wU')'+U
       =S(\phi)\,[c+(1-c)\mathbf1_{\{U>h\}}].
 \tag{1}
$$
Use the regular solution at both poles. Count bounded $C^1$ profiles, piecewise classical off their margins. Require the set $\{U=h\}$ to be finite, contained in the open interval and composed of simple crossings. The set may be empty. Use the strict stability test on page 2.

**Question.** For every fixed tuple $(\beta,c,h,d)$, are there at most **thirteen** such strictly stable profiles?

The temperature equation is continuous in space, with no truncation of its solution or of the annual insolation. The emission law is linear in the shifted temperature. No symmetry is imposed on the profile. Reflected profiles count separately when distinct, and entirely icy and entirely open planets count when admissible.

\newpage

# Stability and results

Write $a_1<\cdots<a_m$ for the crossings, $v=U'$, $w_i=w(a_i)$, $b_i=(1-c)S(a_i)$. Define strict stability by positivity, for every nonzero real test $f$, of
$$
 Q[f]=\int_{-\pi/2}^{\pi/2} w(d^2 |f'|^2+f^2)\,d\phi
                -\sum_{i=1}^m\frac{w_i b_i}{|v(a_i)|} f(a_i)^2 .
 \tag{2}
$$
Use locally absolutely continuous tests of finite integral in the first term. Interior point evaluation is continuous on this energy space. The negative contributions are the variation of absorbed heat from displacement of the switching levels. This definition fixes the linear test even for the discontinuous albedo; no nonlinear stability assertion at a grazing contact is involved.

**Theorem 1.** At any allowed parameters, a strictly stable profile has at most four margins. If annual insolation is monotone on each hemisphere the bound improves to two.

**Theorem 2.** Fix
$$
        \sin\beta=4/5,\qquad c=1/2,\qquad h=3/4 .
 \tag{3}
$$
There are at least thirteen strictly stable profiles for every $0<d\le10^{-6}$. For all sufficiently small positive $d$ there are exactly thirteen at these fixed values. The latter exclusion of other profiles is asymptotic; we do not assert that its threshold is $10^{-6}$.

In particular thirteen cannot be lowered as a proposed universal bound. Counting margins alone does not bound the number of profiles with the same pattern at other parameters. We do not prove uniqueness for a given pattern throughout the parameter space.

\newpage

# Thirteen patterns on one planet

For (3), the annual mean falls below one and then rises through one in each hemisphere when going from equator to pole. In the limit of weak diffusion the four roots in increasing latitude are approximately
$$
        -1.14462,\quad -0.41210,\quad 0.41210,\quad 1.14462
$$
in radians. The leading temperature at a margin is the mean of the two local radiative equilibria. It is therefore $3S/4$, explaining the level $S=1$ at this choice of threshold.

\begin{center}
\includegraphics[width=\linewidth]{climates.png}
\end{center}

Each code specifies the five successive regions from the south pole to the north pole, with zero for ice and one for water. A code changes only at some of the four possible margins. An upward crossing of temperature may occur where $S$ is increasing and a downward crossing where it is decreasing. In the proof we first construct each such choice and later show why the orientation is forced for stable solutions in this limit.

The figure depicts limiting latitudes. It is not an estimate of how many climates are realized on a specific planet, nor is it drawn from a finite spectral truncation. The exact branch count at (3) for sufficiently small $d$ is two with no margin, four with one, four with two, two with three and one with four.

\newpage

# A second formula for the annual mean

Write $s=\sin\beta$, $t=\cos\beta$, and $z=\tan\phi$ for northern latitudes. There is a useful alternative expression
$$
 S(\phi)=\frac{2 A(z)}{\sqrt{1+z^2}},\qquad
 A(z)=\mathbb E\left|\sqrt{1-Y^2}\cos\psi+zY\right|,
 \tag{4}
$$
where $Y=s\sin\lambda$ and $\psi,\lambda$ are independent uniform angles. The annual mean is even in latitude.

Indeed take the absolute dot product between a surface normal at latitude $\phi$, uniform in longitude, and a unit vector uniform in the orbital plane. Averaging first over the orbital circle gives $2/\pi$ times the norm of the projection of the normal on that plane. Its normal direction has tilt $\beta$, so twice this expectation gives (1)'s insolation, after a change of longitude. Averaging in the opposite order gives (4) since the vertical component of the orbit vector is distributed as $Y$.

This also shows $S>0$, $S\le4/\pi$, $|S'|\le4/\pi$. For the derivative bound use the first, projection-norm representation. The derivative of the surface normal with respect to $\phi$ has norm one. For any given latitude the projection vanishes for at most finitely many longitudes, so dominated convergence yields continuous first derivatives including at the polar circles. The derivative at the poles is zero by symmetry of the longitude average. In particular the threshold at the polar circles does not introduce a discontinuity in $S'$.

The following argument derives the shape needed here from the integral itself. The movement of the minimum with obliquity has also been studied by Dobrovolskis.

\newpage

# A convex part and a concave part

Let $R=\sqrt{1+z^2}$, $z_0=t/s$ and
$$
          B(z)=(1+z^2)A'(z)-z A(z).
$$
Then $S'(\phi)=2 B(z)/R$ and $B(0)=0$. For $z\ne z_0$,
$$
 A''(z)=\frac4{\pi^2}\int_0^{\min(s,1/R)}
       \frac{y^2\,dy}{\sqrt{s^2-y^2}\sqrt{1-R^2 y^2}} .
 \tag{5}
$$
For fixed $y$, the first derivative of the inner absolute-value mean changes continuously from the unsaturated regime to a constant. Its second derivative inside $|zy|<\sqrt{1-y^2}$ is $2y^2/(\pi\sqrt{1-R^2 y^2})$ by the arcsine law of $\cos\psi$, and vanishes outside. The density of $Y$ gives (5). One may integrate the nonnegative second derivative first on intervals in $z$ by Tonelli; no delta term occurs at saturation. Away from $z_0$ the displayed expression is smooth by fixing the endpoint as below.

For $0<z<z_0$ the integral increases strictly, with positive derivative. For $z>z_0$ change variables to $v=Ry$:
$$
 R^3 A''(z)=\frac4{\pi^2}\int_0^1
       \frac{v^2\,dv}{\sqrt{s^2-v^2/R^2}\sqrt{1-v^2}} .
$$
It has strictly negative derivative. As
$$
             B''(z)=R^{-1}\frac{d}{dz}(R^3 A''(z)),
$$
$B$ is strictly convex up to $z_0$ and strictly concave beyond. It is continuous through $z_0$; we will not need finiteness of its derivative there.

\newpage

# Number of changes of slope

From page 5,
$$
 A''(z)=\frac{1}{\pi s z^3}+O(z^{-5})
                        \qquad(z\to\infty).
$$
Here $\int_0^1 v^2/\sqrt{1-v^2}\,dv=\pi/4$. Also $A'(z)\to m=2s/\pi$ and $A(z)-mz\to0$, by dominated convergence in (4) after subtracting $z|Y|$; the remaining limiting integrand averages to zero. Integrating twice gives
$$
 \begin{aligned}
 A'(z)&=m-\frac1{2\pi s z^2}+O(z^{-4}),\\
 A(z)&=mz+\frac1{2\pi s z}+O(z^{-3}),\\
 \lim B(z)&=\frac{2s^2-1}{\pi s}.
 \end{aligned}
$$
The strictly concave part of $B$ must be strictly increasing: a nonpositive derivative anywhere would force eventual linear decrease, contrary to this finite limit.

If $B(z_0)\le0$, the initial convex part lies strictly below zero on its interior. A sign change is then possible only at $z_0$ or on the increasing part. If $B(z_0)>0$, the increasing part stays positive and the ratio $B(z)/z$ is strictly increasing on the initial convex part. This again permits at most one sign change, from negative to positive.

It follows that in a hemisphere $S$ is strictly monotone or has a single interior minimum, with strictly monotone sides. By evenness the whole planet has at most four successive intervals of constant derivative sign. This proof works for each fixed obliquity in the question, including transition cases. It requires no uniform bound on second derivatives at the polar circles.

\newpage

# Differentiating a stationary profile

Write $\alpha=c+(1-c)\mathbf1_{\{U>h\}}$ and let $\sigma_i=\operatorname{sign}v(a_i)$. The bounded source in (1) gives $0<U\le4/\pi$ by comparison. At each pole $v=O(w)$ by integrating the flux equation with zero limiting flux. This follows from boundedness and regularity; a nonzero limiting flux would give a logarithmic singularity.

Distributional differentiation in latitude gives
$$
 \mathcal L_1 v=\alpha S'+\sum_i \sigma_i b_i\delta_{a_i},
             \qquad \mathcal L_1=\mathcal L_0+d^2/w^2 .
 \tag{6}
$$
Indeed $\mathcal L_0 U=-d^2 U''+d^2\tan\phi\,U'+U$. Differentiating the drift coefficient gives the positive curvature term. At a simple crossing $\alpha$ jumps by $\sigma_i(1-c)$ without any latitude factor. The delta here is relative to $d\phi$; testing in the spherical measure multiplies it by $w_i$.

Take one connected component $J$ of $\{v\ne0\}$ which contains a margin. Extend $v|_J$ by zero and denote the result by $v_J$. It has finite energy, since $v$ is continuous, is piecewise differentiable with bounded derivative near each pole at fixed parameters, and vanishes at the component endpoints. Test (6) with $v_J$. The point sources contribute $\sum_{a_i\in J} w_i b_i |v(a_i)|$, exactly the correction in (2) moved to the left. Thus
$$
          Q[v_J]+d^2\int_J v^2/w\,d\phi
                     =\int_J w\alpha S'v\,d\phi .
 \tag{7}
$$
The pole boundary terms vanish by the estimates just given.

\newpage

# A global restriction from stability

For a stable profile the left side of (7) is positive. Thus somewhere in $J$ the annual slope $S'$ has the same strict sign as $v$ there. Each margin lies in a different component: on one component $U$ is strictly monotone. Moreover the successive crossing signs alternate because all the zeros of $U-h$ are simple.

Consequently the margins select an ordered list of points of alternating strict signs of $S'$. Page 6 allows at most four such points, or at most two in the monotone-hemisphere case. This proves Theorem 1. The selected points need not be the actual crossing latitudes. In particular this argument does not justify assigning a fixed stable ice line to each insolation slope at arbitrary diffusion.

## Exact stability matrix

Use the positive, symmetric Green kernels $G_j$ of $\mathcal L_j$ relative to $w\,d\phi$, $j=0,1$, with regular poles. The underlying energy for $j=1$ adds $d^2\int f^2/w$ to the first integral in (2). Existence at interior evaluation points follows by the Riesz representation theorem, positivity by the maximum principle. On the two sides of the evaluation point the kernels are products of regular left and right solutions, matched with the flux jump. These facts also follow by solving the one-dimensional homogeneous equation away from the source.

Let $P_i=w_i b_i$. Condition (2) is equivalent to positive definiteness of
$$
        M_{ij}=\delta_{ij}|v(a_i)|/P_i-G_0(a_i,a_j).
 \tag{8}
$$
In the positive energy inner product the evaluation map has Gram matrix $[G_0(a_i,a_j)]$. After scaling the rows by $\sqrt{P_i/|v(a_i)|}$, strict positivity means the squared operator norm is less than one. The finite rank ensures attainment for a nonzero norm. Congruence gives (8). For $m=0$ the test is automatic.

\newpage

# Prescribing a step pattern

Choose ordered candidate edges $a_i$, a southern phase and the resulting alternating signs $\sigma_i$ of the absorptivity jumps. Let $U$ now solve the **linear** problem with that chosen $\alpha$ even before threshold consistency is checked. Existence and uniqueness follow from the positive energy. Boundedness and flux regularity follow as on page 7. Put
$$
       F_i=U(a_i)-h,\qquad
       R=\mathcal L_1^{-1}(\alpha S').
$$
In this section $R$ denotes a function, distinct from the scalar on page 5. The derivative at the prescribed edges satisfies
$$
              v(a_i)=R(a_i)+
                \sum_j \sigma_j P_j G_1(a_i,a_j)
 \tag{9}
$$
by (6). Also $\|R\|_\infty\le4/\pi$ by the maximum principle. Differentiation under movement of the steps yields
$$
     \partial_{a_j}F_i
           =\delta_{ij}v(a_i)-\sigma_j P_j G_0(a_i,a_j).
 \tag{10}
$$
The second term uses continuity of the Green kernel at the edges, and the first uses differentiability of the temperature even through a jump in its second derivative.

For later use define the diagonal quantity
$$
 D_i=\sigma_i v(a_i)-P_i G_0(a_i,a_i).
$$
In terms of the data it equals
$$
 \sigma_i R(a_i) -P_i(G_0-G_1)(a_i,a_i)
           +\sum_{j\ne i}\sigma_i\sigma_j P_j G_1(a_i,a_j).
 \tag{11}
$$
For an actual stable profile $D_i>0$ is necessary by (8). Conversely, at a consistent crossing, diagonal dominance of the matrix with diagonal $D_i$ and off-diagonal $-\sqrt{P_iP_j}G_0(a_i,a_j)$ suffices for stability.

\newpage

# Kernel bounds on the test latitudes

In the rest of the proof use (3). All angles are in radians. We record estimates valid for $0<d\le10^{-6}$ and $|x|,|y|\le1.17$:
$$
 \begin{aligned}
 0<G_j(x,y)&\le (10/d)e^{-|x-y|/(2d)},\\
 0\le G_0(x,x)-G_1(x,x)&\le 50d,\\
 G_1(x,y)&\ge (10d)^{-1}\quad (|x-y|\le d).
 \end{aligned}
 \tag{12}
$$
We also need a closer comparison of exponential rates to separate clusters in the limit. Here is a derivation.

On $[-b,b]$, $b=1.30$, conjugate by $g=\sqrt w f$. The bulk operators relative to Lebesgue measure become
$$
   -d^2 g''+(1+d^2 V_j)g,\qquad
     V_j=-1/4+(j-1/4)\sec^2\phi,\quad j=0,1 .
$$
The kernels in these variables are $\sqrt{w(x)w(y)}\,G_j(x,y)$. On this larger interval $|V_j|\le12$ since $\cos b>0.26$.

For a source in the smaller interval the positive regular solution outside the source decreases toward the right pole on its right and increases from the left pole on its left. This follows by integrating $(w f')'=w(1/d^2+j/w^2) f$ from the relevant pole. The regular solutions have zero limiting flux: the $j=0$ solution is bounded and for $j=1$ the finite-energy branch is of first order in the polar distance by the indicial equation. Multiplication by $\sqrt w$ preserves the outward derivative sign at the two cut points $\pm b$.

\newpage

# Bounding both Green kernels

Set $\nu_\pm=\sqrt{1\pm12d^2}$. The conjugated kernel is bounded below by the Dirichlet kernel with constant potential $\nu_+^2$ and above by the Neumann kernel with constant potential $\nu_-^2$ on $[-b,b]$. For the lower comparison the boundary values of the true kernel are positive. For the upper one its outward derivatives are nonpositive, as just seen. Subtract the equations and use the maximum principle; their point sources have identical strengths.

For $x\le y$, the two comparison kernels have the form
$$
 \frac{e^{-\nu(y-x)/d}}{2d\nu}\,
 \frac{(1\pm e^{-2\nu(x+b)/d})(1\pm e^{-2\nu(b-y)/d})}
             {1-e^{-4\nu b/d}},
$$
with plus signs for Neumann and minus signs for Dirichlet. This follows by matching the two hyperbolic solutions. On the smaller interval the factor after the first fraction differs from one by at most $d^2$ since $b-1.17=0.13$. For instance $5e^{-0.2/d}<d^2$ throughout the specified range. Also $|\nu_\pm^{-1}-1|\le7d^2$.

Thus on the diagonal both original kernels differ from $1/(2d w(x))$ by at most $5d/w(x)$. The nonnegative sign of $G_0-G_1$ on the diagonal follows from the variational characterization of the squared point-evaluation norm with the extra positive term for $j=1$. Since $w>0.39$ on the smaller interval this proves the diagonal assertion of (12).

The same comparison gives
$$
       \frac{1}{3d}e^{-|x-y|/d}\le G_j(x,y)
                         \le\frac{3}{d}e^{-|x-y|/d},
 \tag{13}
$$
since $|\nu_\pm-1|\le7d^2$ and $|x-y|\le2.34$. This implies the other bounds of (12).

\newpage

# Four crossing boxes from exact insolation

At (3), $4/\pi$ still bounds $S$ from above. Using $\sqrt{1-z^2}\ge1-z^2$ on the defining integral gives
$$
 S\ge\frac4\pi\left[1-\tfrac12 s^2\cos^2\phi
                                      -t^2\sin^2\phi\right]
           \ge\frac4\pi\frac{16}{25}>0.81 .
$$
Thus $cS<0.64<h=0.75<0.81<S$ globally.

Take northern intervals $I=[0.40,0.42]$ and $J=[1.13,1.16]$. The program **seasons.py** proves the following strict endpoint comparisons.
$$
 \begin{array}{c|cc}
 \phi & S(\phi)-1 & S'(\phi)\\ \hline
 0.40 & >0.001 & <-0.06\\
 0.42 & <-0.001 & <-0.06\\
 1.13 & <-0.001 & >0.06\\
 1.16 & >0.001 & >0.06
 \end{array}
$$
By the shape theorem there are exactly two northern level-one roots, one in each interval. In particular the pole and equator are not roots. The first interval lies below $\pi/2-\beta$ and the second above it. On the first the convex $B$ from page 5 is negative and bounded above by its larger endpoint value. On the second the increasing $B$ is positive. Using $S'=2w B$ and the endpoint cosine ratios gives $S'<-0.05$ throughout $I$ and $S'>0.05$ throughout $J$.

By reflection the four boxes, in order, are $-J,-I,I,J$. Their respective signs of $S'$ are $-,+,-,+$. Each has exactly one simple root of $S=1$.

\newpage

# Verifying the four signs

Let $Y$ be the norm of the orthogonal projection of the surface normal onto the orbital plane. Its minimum over longitude at the four northern endpoints is $|s\sin\phi-t\cos\phi|>0.18$. This follows by maximizing the absolute dot product in the insolation formula at an endpoint of the range of $\cos\gamma$. The normalized integral is $4/\pi$ times the average of $Y$ on $[0,\pi]$.

In this representation
$$
    |\partial_\gamma Y|\le1,\qquad
    |\partial_\gamma\partial_\phi Y|\le1+1/Y .
$$
Indeed the first and mixed derivatives of the unprojected normal have norms at most one. The Hessian of the norm at a nonzero vector has operator norm the reciprocal of its length. The same bound holds for $|\partial_\phi^2Y|$.

For $M$ equal midpoint panels on $[0,\pi]$, the average distance from the panel midpoint is $\pi/(4M)$. Hence the errors in $S$ and $S'$ are bounded by $1/M$ and $(1+1/\min Y)/M$ respectively. The code evaluates both sums and adds these errors in ball arithmetic, with 16384 panels at 100 bits and 32768 at 180 bits. It compares intervals to the strict thresholds before any decimal printing.

## A small extension of each box

Set $r=10^{-4}$. On the four boxes extended by $r$ on each side, $Y>0.17$ by the same projection formula: the closest points to the polar circle are the two inner-facing endpoints and the change under extending them is at most $r$. Thus $|S''|<10$ there. On each extended box the signed derivative is greater than $0.049$ in the corresponding direction. We use the weaker $0.04$ below.

\newpage

# Choosing the regional phases

A word $(z_0,\ldots,z_4)\in\{0,1\}^5$ uses the five regions separated by the four boxes, with 1 for water. Require
$$
    \tau_i (z_i-z_{i-1})\ge0,\qquad
    (\tau_1,\tau_2,\tau_3,\tau_4)=(-1,1,-1,1).
$$
This allows no change or a change in the insolation direction. The numbers of partial words ending in 0 and 1 start at $(1,1)$ and update by adding one count to the other, successively
$$
        (2,1),\quad (2,3),\quad (5,3),\quad (5,8).
$$
Thus there are thirteen words. Each constant word gives a strictly stable solution for every $d$ by the global source inequalities on page 12 and the constant comparison principle.

For a nonconstant word put a variable margin in each box where a change is requested. The other boxes do not contain prescribed jumps. Solve the linear temperature equation on page 9, with the jumps chosen by the word. Throughout the product of boxes $\sigma_i$ equals the sign of $S'$ on that edge's box. Distinct margins are separated by more than $0.7$ and all are at least $0.4$ from the poles.

To establish existence for every $0<d\le10^{-6}$ we show the following:
   
1. On each pair of opposite box faces the temperature residual for that margin has opposite signs, independently of the other margins.
2. Every simultaneous zero has exactly the prescribed phases and strict stability.
3. Each product of boxes has at most one such zero.

In these steps a uniform error of order $10^{-4}$ in temperature is enough for existence. The stability test is more delicate because it subtracts two terms of order $1/d$.

\newpage

# Comparing with a flat step

Within $|y-a_i|\le r$ replace the spherical operator by $1-d^2\partial_y^2$ and freeze the illumination at $S_i=S(a_i)$. The bounded whole-line solution with the same single step is
$$
 V_i(y)=\tfrac34 S_i+
    \sigma_i\frac{S_i}{4}\operatorname{sign}(y-a_i)
                     (1-e^{-|y-a_i|/d}) .
$$
It is continuously differentiable. For the original linear equation its residual in this interval is bounded by $2r+4d$, since $|S'|<2$, $|\tan y|<4$ and $|V_i'|<1/d$.

For $|x|\le r$ use
$$
      B(x)=e^{-(r+x)/(2d)}+e^{-(r-x)/(2d)} .
$$
In the shifted latitude variable $x=y-a_i$, both $\mathcal L_0 B$ and $\mathcal L_1 B$ are nonnegative: the zero-order minus second-derivative contribution is $3B/4$ and the drift magnitude is at most $2d B$. The boundary discrepancy is below four. By comparison,
$$
    |U(y)-V_i(y)|\le 2r+4d+4 B(y-a_i).
$$
For $|y-a_i|\le r/2$ the bound is less than $0.00021$. This is a comparison on both sides of the step, since the derivatives match there.

At $a_i$ the residual therefore has the sign of $S_i-1$ on either box face, by the endpoint bounds of page 12. By continuity, the Poincaré–Miranda theorem applied to the vector with components $\sigma_i F_i$ gives a simultaneous zero in the interior. The inequality holds on each face even if every other proposed edge is at a box endpoint.

\newpage

# No unrequested crossings

Take a simultaneous zero. In $|y-a_i|\le d$ formula (9), evaluated at $y$ with the kernel's first argument changed, gives $\sigma_i v(y)>0$. Indeed the own-source term is at least
$$
          \frac{0.39\cdot0.81}{20d}
$$
by (12), while the regular term is at most two in absolute value and the other sources together cost at most $(30/d)e^{-0.3/d}$. Here $P_i=w_i S_i/2$. Thus $U$ crosses in the prescribed direction.

For $d\le |y-a_i|\le r/2$, compare $V_i(y)$ to $V_i(a_i)$. Their difference in magnitude is at least $(0.81/4)(1-e^{-1})>0.12$, which dominates twice the error on page 15. Thus these points are on the prescribed side as well.

Finally consider any point at latitude distance at least $r/2$ from all margins. In the spherical ball of geodesic radius $r/2$ about the point the source is entirely of one type. The temperature is the zonal solution on the sphere, so the same elliptic comparison applies in this ball even at a pole. For geodesic distance $\theta$ from the center put
$$
              W=\frac{1-\cos\theta+2d^2}{1-\cos(r/2)} .
$$
Then $(1-d^2\Delta_{\mathbb S^2})W\ge0$ since $\Delta_{\mathbb S^2}\cos\theta=-2\cos\theta$. On the boundary $W\ge1$. In an ice ball use $0.64+2W$ as upper barrier; in a water ball use $0.81-2W$ as lower barrier. At the center $2W<0.004$. Both barriers certify the required strict signs, completing the global test.

\newpage

# Stability with an explicit margin

On $|y-a_i|<r$ the source of the regular term in (9) has $\sigma_i\alpha S'\ge0.02$ by page 13. The same barrier as on page 15 gives
$$
             \sigma_i R(y)\ge0.019-4 B(y-a_i).
$$
Indeed $\mathcal L_1(0.019)<0.02$ there, $B$ is a supersolution and $|R|<2$. Hence $\sigma_i R(a_i)>0.018$. By (11) and (12), throughout the proposed boxes,
$$
     D_i>0.018-50d-\frac{30}{d}e^{-0.35/d}>0.017 .
$$
At a simultaneous zero, the matrix in the last paragraph of page 9 is strictly diagonally dominant with positive diagonal: the sum of off-diagonal magnitudes in any row is at most $(30/d)e^{-0.35/d}$. Thus it is positive definite. By (8) the profile is strictly stable.

For uniqueness in the box, multiply row $i$ of the Jacobian (10) by $\sigma_i$. The diagonal is $D_i$, with the same upper bound on the sum of the absolute off-diagonal entries. These bounds were derived without assuming $F=0$. For any two points in the product, integrate the signed Jacobian along the line segment between them. The average matrix is still strictly diagonally dominant, hence nonsingular. Therefore the signed residual map is injective.

The words give distinct solutions: whenever two codes differ, a region between consecutive boxes or adjacent to a pole has different phases. This proves the explicit lower bound of Theorem 2. It also identifies exactly one solution of each prescribed orientation pattern in its chosen product of boxes. To prove the eventual exact count it remains to consider stable profiles whose edges could evade these boxes or coalesce.

\newpage

# A margin cannot hide at the pole

Take a sequence of strictly stable profiles with parameters (3) and $d\downarrow0$. By Theorem 1 and passage to a subsequence fix the number of margins, their signs and the southern phase. We may suppose there is at least one margin. We first prove that every margin's distance to either pole divided by $d$ tends to infinity.

Write $\theta$ for colatitude measured from the nearer pole and $\rho$ for the colatitude of a margin. Near the pole, integration of (1) with bounded right side gives
$$
                 |U_\theta(\rho)|\le C\rho/d^2 .
$$
If $\rho/d\to0$, use a test equal to one through $\theta=\rho$, falling as $\log(d/\theta)/\log(d/\rho)$ through $\theta=d$, then zero. In (2) the gradient energy is at most $d^2/\log(d/\rho)$. The mass integral is $o(d^2)$ by scaling $\theta=d x$ and bounded convergence. The single negative term of this margin alone has magnitude
$$
            \sin\rho\, b_i/|U_\theta(\rho)|\ge c_0 d^2
$$
for an absolute $c_0>0$. This contradicts stability.

We can now pass to a subsequence on which every ratio to a chosen pole tends to infinity or to a strictly positive finite number. Suppose some stay finite. In the coordinate $x=\theta/d$, let $u_d(x)=U(\theta)$ in polar notation and $w_d(x)=\sin(dx)/d$. The equation becomes
$$
          -(w_d u_d')'+w_d u_d=w_d\alpha S .
$$
On compact sets $w_d\to x$. The integral flux bound gives $|u_d'|\le Cx$ there, and the differential equation bounds the piecewise second derivative uniformly. The first derivative is continuous at each jump, so a subsequence converges in $C^1$ on compact sets, including zero.

\newpage

# The polar limit is unstable

Scale (2) by $d^{-2}$ and use a fixed smooth compactly supported test equal to one around any proposed finite positive limiting edge. The positive integral stays bounded and the term for that edge is
$$
                  -w_d(x_i)b_i/|u_d'(x_i)|.
$$
Thus the scaled slope is bounded away from zero. Two such margins cannot merge, since consecutive ones have opposite slopes and the derivatives converge uniformly. All bounded limiting margins are therefore distinct and simple.

The limiting bounded solution $u$ has piecewise constant forcing with finitely many jumps between two values, namely $S_{\rm pole}$ and $c S_{\rm pole}$. It obeys
$$
             -u''-u'/x+u=\alpha S_{\rm pole},
                \qquad u'(0)=0 .
$$
Stability passes to nonnegativity on compact tests for
$$
 Q_{\rm pol}[f]=\int_0^\infty x(f'^2+f^2)\,dx
                 -\sum_i x_i b_i^* f(x_i)^2/|u'(x_i)|,
$$
where $b_i^*=(1-c)S_{\rm pole}$. In this formula the $x_i$ now denote the finite limits. The jumps follow from the alternating phases and from convergence of the insolation. No assertion about threshold tangencies away from them is needed.

Differentiate the limiting equation and put $v=u'$. Just as in (7), but now with constant illumination, integration gives
$$
                Q_{\rm pol}[v]=-\int_0^\infty v^2/x\,dx<0 .
$$
Indeed $v=O(x)$ at zero and decays exponentially at infinity: beyond the last jump the bounded solution minus the constant forcing is a multiple of the modified Bessel function $K_0(x)$. Thus $v$ can be used by compact cutoff and approximation in the energy norm. The strict sign follows from a simple edge. This contradiction excludes the polar limit.

\newpage

# Separating the margins on the diffusion scale

Center at any margin $a$ and use $y=(\phi-a)/d$. Both ends of the scaled interval tend to infinity in absolute value, by the polar result. On compact sets $w(a+dy)/w(a)\to1$ in $C^1$, since $d/w(a)\to0$. After passing to a subsequence each other margin either stays at finite scaled distance or escapes.

The rescaled temperatures are precompact in $C^1$ on bounded intervals. Indeed the rescaled weighted flux has bounded derivative by (1), with the weight normalized as above. Boundedness of temperature gives a bounded slope at some point in a slightly larger interval by the mean value theorem. Thus all slopes there are bounded, then the piecewise second derivatives are bounded. Testing (2) after division by $d w(a)$ shows that at every finite scaled margin the slope is bounded away from zero, as on page 19. Merging in the scaled variable is again impossible.

Writing $S_*$ for the limiting local insolation, a limit $u$ on the line satisfies
$$
          -u''+u=\alpha S_*
$$
with finitely many jumps. The limiting stability form is nonnegative:
$$
 Q_{\rm line}[f]=\int_{\mathbb R}(f'^2+f^2)\,dy
            -\sum_i(1-c) S_* f(y_i)^2/|u'(y_i)|.
$$
The derivative $v=u'$ decays exponentially at both ends. Differentiation gives $Q_{\rm line}[v]=0$. If there were at least two jumps, $v$ would take both signs. But $|v|$ has the same zero form value, so by polarization it solves the homogeneous linearized equation. Between consecutive opposite slopes it would be a nonnegative solution of $-f''+f=0$ vanishing inside and positive at both ends, which is impossible. Thus all distinct margins separate by distances much larger than $d$.

\newpage

# The only possible limiting locations

The bounded whole-line limit around each margin now has one step at $y=0$. Matching the two bounded exponential solutions gives its value at zero as $(1+c)S_*/2$. Since the value is also $h$, parameters (3) force
$$
                               S_*=1.
$$
By page 12 the limits lie strictly inside the four boxes. This also excludes margins approaching the poles more slowly than $d$, because neither pole has the required insolation.

At a margin $a_i$ with limit $a_*$ the regular term of (9) satisfies
$$
            R(a_i)\longrightarrow\tfrac{1+c}{2}S'(a_*).
 \tag{14}
$$
Indeed rescale $R$ on the same compact intervals as on page 20. Its uniform bound and bounded source give the same compactness, the extra potential $d^2/w^2$ tends to zero and the forcing converges to one step between $cS'(a_*)$ and $S'(a_*)$. Uniqueness of the bounded line solution gives (14) on every subsequence.

There may still seem to be a problem if two physical margins approach the same simple root at distances much larger than $d$. The off-diagonal Green term then need not be small in absolute value: a factor $1/d$ precedes the exponential. We therefore compare the signs and **relative** magnitudes on each side of a given margin, rather than discard all the other terms.

\newpage

# Excluding extra branches in the limit

On either side of $a_i$, the nearest margin, if present, contributes negatively to the last sum in (11), since crossing signs alternate. For any more distant margin $a_j$ on that side, with $a_k$ the nearest, (13) gives
$$
 \frac{P_j G_1(a_i,a_j)}{P_k G_1(a_i,a_k)}
          \le 9\,\frac{P_j}{P_k}\exp(-|a_j-a_k|/d)
             \ \longrightarrow\ 0 .
$$
All margins are eventually in the boxes and the ratios of $P$ are bounded. There are at most four margins, so each side contributes a nonpositive sum for all sufficiently small $d$ on this sequence. The diagonal correction in (11) is also nonpositive. Strict stability gives
$$
                 0<D_i\le \sigma_i R(a_i).
$$
By (14) and the simplicity of the level-one root, every limiting crossing must have the same orientation as $S'$ there. Two or more approaching the same root would include consecutive opposite orientations. Therefore each box holds at most one margin.

We have proved that on every such subsequence the ordered phase pattern must be one of the thirteen words and the edges eventually enter their specified boxes. By page 17 each of these words gives at most one solution there. If extra strictly stable profiles existed for arbitrarily small $d$, selecting one outside the constructed list at each of a sequence of such values would contradict this conclusion after extraction. This completes Theorem 2.

These estimates are at the fixed parameters (3). In particular, as obliquity or threshold varies, a limiting root could tend to an extremum of insolation and the sign argument from (14) would lose its strict margin.

\newpage

# Testing a proposed excess count

An example with fourteen strictly stable profiles would disprove the proposed upper bound. It is enough in principle to consider rational $s=\sin\beta,c,h,d$: every finite list at a strict example persists under small parameter changes.

Indeed, fix one profile and prescribe its phases. The map in (10) has nonsingular Jacobian at a stable profile. In matrix form it is
$$
      DF=M\,\operatorname{diag}(P_j\sigma_j)
$$
by (8)–(10). The linear Green solution and edge Jacobian depend continuously on the parameters near the profile. One way to see this is that at positive $d$ the weighted energy norms for nearby diffusion lengths are uniformly equivalent. The resolvents are continuous by subtraction of their weak equations. On compact interior intervals evaluation is continuous, and flux integration gives continuous dependence of the temperature slopes as well. For variations of the step locations the right sides converge in weighted $L^2$. The bounded insolation varies uniformly with obliquity.

The parameter version of the implicit function theorem, or a local contraction with the inverse Jacobian held fixed, therefore continues the zero. The phase inequalities persist near each crossing by its strict slope, and on the rest by compactness and a strict temperature gap. Uniform convergence up to the poles follows also from the flux integral there: bounded sources and $d$ bounded away from zero give a common $O(w)$ slope bound near each pole. The matrix stays positive definite. A constant phase needs only the strict temperature gap.

For finitely many distinct solutions take disjoint neighborhoods and intersect the parameter neighborhoods. This gives the rational approximation assertion. A rigorous numerical example must validate all edge positions, all intervening signs and (8) at the same parameter tuple. A list of sampled temperature curves without control between samples would not suffice.

\newpage

# Independent finite-diffusion diagnostics

The numerical program **profiles.py** computes the root locations using the day average in (4), rather than the direct longitude integral of **seasons.py**. With $a=w\sqrt{1-Y^2}$ and $b=|\sin\phi\,Y|$ the average of $|a\cos\psi+b|$ is $b$ for $b\ge a$ and
$$
           \frac2\pi\left(\sqrt{a^2-b^2}+b\arcsin(b/a)\right)
$$
otherwise. Quadrature is split where the regimes meet.

For an additional finite-$d$ calculation let $l$ be the left regular positive homogeneous solution of (1). Propagate
$$
 m=d\,l'/l,\quad z=\log l,\quad
 A(x)=\frac{\int_{-\pi/2}^x w l S\,d\phi}{d w(x) l(x)} .
$$
The equations are
$$
 m'=(1-m^2)/d+m\tan x,\quad z'=m/d,\quad
 A'=(S-mA)/d+A\tan x .
$$
Reflect for the other pole. Restore the step multipliers by differencing the accumulated integrals at the edges. If $A_-,A_+$ are the resulting left and right contributions and $m_-,m_+$ the inward logarithmic slopes, then at the edge
$$
       U=\frac{A_-+A_+}{m_-+m_+},\qquad v=(m_- U-A_-)/d.
$$
The diagonal Green entry is $1/[dw(m_-+m_+)]$ and ratios of homogeneous solutions give the off-diagonal entries.

At $d=0.003,0.006$ this shooting calculation found a root for each of the eleven nonconstant words with oriented slopes and positive matrix eigenvalues. These are diagnostics outside the explicit proof range; no finite-$d$ count is inferred from them. The figure uses the limiting positions.

\newpage

# References and open question

- A. Nadeau and R. McGehee, [A simple formula for a planet's mean annual insolation by latitude](https://arxiv.org/abs/1510.04542v2), Eq. (1). We use the original integral, with a longitude shift, not the polynomial fit.
- A. R. Dobrovolskis, [On a planet's annual mean insolation](https://doi.org/10.1016/j.icarus.2020.114297) (2021), on the migration of the minimum.
- E. Landgren and A. Nadeau, [Comparison of Two Analytic Energy Balance Models Shows Stable Partial Ice Cover Possible for Any Obliquity](https://doi.org/10.3847/PSJ/ac603d), [preprint](https://arxiv.org/abs/2008.08671), Eq. (1), the spherical diffusion operator and Sec. III on caps and belts.
- A. Nadeau and E. Jaschke, [Stable asymmetric ice belts in an energy balance model of Pluto](https://doi.org/10.1016/j.icarus.2019.04.032) (2019), on hemispheric asymmetry with two ice lines.
- S. Bensid and J. I. Díaz, [On the exact number of monotone solutions of a simplified Budyko climate model and their different stability](https://arxiv.org/abs/1808.03979v3), Theorem 1.1. That interval problem fixes the polar temperature and has constant diffusion and forcing.
- G. Del Sarto and G. Floridia, [Variational structure of energy-balance climate models with heterogeneous insolation](https://arxiv.org/abs/2610.33797v1), on continuation from homogeneous states in a Sellers-type model.

The global count question is proposed here. It concerns all simple-crossing zonal profiles, not the number of artifacts of spectral truncation (Physics Commons PC-91145). The partial results are for review. A universal upper bound still has to treat finite diffusion, including parameter choices near degeneracies of the annual forcing.
