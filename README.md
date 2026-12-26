# Transverse Magnetohydrodynamic (MHD) Arc Deflection & Radial Keep-Out Envelope in UHV

This component implements the analytical modeling and geometric visualization of transverse magnetohydrodynamic (MHD) arc deflection ($m = 1$ kink instability) for a Debye-shielded tungsten vapor plasma filament across an ultra-high vacuum (UHV) inter-electrode gap ($d = 1.6315\ \mathrm{mm}$). It evaluates parabolic lateral bowing, off-axis incidence angles, and safety clearance boundaries to prevent surface flashover on adjacent dielectric supports and chamber hardware.

## 📊 Visual Output

The script renders a scaled 2D longitudinal cross-section ($`z–r`$ plane) illustrating the discharge dynamics and structural clearance criteria during the $t_{\mathrm{impact}} = 383\ \mathrm{ns}$ ballistic window:

* **Electrode Boundaries:** Maps the divergent Rogowski cathode nozzle ($z \leq 0$) and the hollow asymmetric Morin anode ($z \geq d$) including the central Bethe micro-orifice lips ($r_{\mathrm{ori}} = 0.2154\ \mathrm{mm}$).
* **MHD Deflection Regimes:** Plots the parabolic transverse trajectories across three plasma confinement states: diffuse ($\delta_{\max} = 0.18\ \mathrm{mm}$, $r_c = 100\ \mu\mathrm{m}$), nominal ($\delta_{\max} = 0.32\ \mathrm{mm}$, $r_c = 75\ \mu\mathrm{m}$, $\theta_{\mathrm{inc}} = 38.1^\circ$), and tightly pinched worst-case ($\delta_{\max} = 0.45\ \mathrm{mm}$, $r_c = 60\ \mu\mathrm{m}$, $r_{\mathrm{env}} = 0.51\ \mathrm{mm}$).
* **Radial Keep-Out Zone:** Highlights the cylindrical exclusion envelope ($r_{\mathrm{safety}} = \pm 1.50\ \mathrm{mm}$, applying an industrial safety factor $\mathrm{SF} = 3.0$) alongside a summary callout of governing plasma parameters ($\lambda_D \approx 9.10\ \mathrm{nm}$, $P_{\mathrm{mag}} = 77.0\ \mathrm{kPa}$, $v_\perp = 2.51\ \mathrm{mm}/\mu\mathrm{s}$, $L_{\mathrm{arc}} = 1.79\ \mathrm{mm}$).

## 🛠️ Technical Details & Specifications

* **Mathematical Foundations:** Models pinned parabolic lateral displacement profiles via $\delta(z) = 4\delta_{\max}\frac{z}{d}\left(1 - \frac{z}{d}\right)$, paired with the parametric Rogowski nozzle curve and the variational Morin profile $r_{\mathrm{ox}}(x) = \sqrt{a^{4/3} x^{2/3} - x^2}$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Generates a publication-grade 2D vector-style figure with non-overlapping dimension annotations, incidence tangents, and plasma parameter callouts.

## 🚀 Quick Start

1. Ensure you have the dependencies installed:
   ```bash
   pip install numpy matplotlib
   ```
2. Run the computational script:
   ```bash
   python mhd_arc_deflection.py
   ```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
