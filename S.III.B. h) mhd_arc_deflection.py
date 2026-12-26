import numpy as np
import matplotlib.pyplot as plt

# Editorial aesthetic configuration
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial']
plt.rcParams['mathtext.fontset'] = 'dejavusans'

# =========================================================================
# 1. REAL MANUSCRIPT PARAMETERS (mm)
# =========================================================================
d_gap = 1.6315       # Inter-electrode gap separation (mm)
a_asym = 10.0        # Longitudinal scale of the asymmetric anode (mm)
r_ori = 0.2154       # Radius of the asymmetric anode micro-orifice (diameter = 0.431 mm)
s_rog = d_gap        # Rogowski design scale (mm)

# Chapter 6 MHD parameters
z = np.linspace(0, d_gap, 500)
delta_diff = 0.18    # Diffuse regime (rc = 100 um)
delta_nom = 0.32     # Nominal regime (rc = 75 um)
rc_nom = 0.075
delta_max = 0.45     # Tightly pinched worst-case regime (rc = 60 um)
rc_max = 0.060
r_env = delta_max + rc_max  # 0.51 mm
r_safety = 1.50      # Radial exclusion cylinder (SF = 3.0)

# =========================================================================
# 2. REAL ELECTRODE GEOMETRY (Aligned at z = 0 and z = d_gap)
# =========================================================================
# A) Divergent Rogowski Nozzle Cathode (z <= 0)
phi_vals = np.linspace(-1.5, 1.35, 300)
x_rog_raw = (s_rog / np.pi) * (phi_vals + np.exp(phi_vals))
r_rog = (s_rog / np.pi) * (np.pi / 2 + np.exp(phi_vals))
# Nozzle exit plane aligned exactly at z = 0
z_rog = -(x_rog_raw - x_rog_raw[0])
r_rog_base = r_rog[0]  # Exit mouth radius (~0.932 mm)

# B) Asymmetric hollow anode (surface of revolution) (z >= d_gap)
x_asym = np.linspace(1e-5, a_asym - 1e-7, 600)
r_asym = np.sqrt(np.maximum(0, (a_asym**(4/3)) * (x_asym**(2/3)) - x_asym**2))
# Orifice plane shifted exactly to z = d_gap
z_asym = (x_asym - x_asym[0]) + d_gap

# =========================================================================
# 3. PARABOLIC MHD ARC BUCKLING / DEFLECTION PROFILES
# =========================================================================
y_diff = 4 * delta_diff * (z / d_gap) * (1 - z / d_gap)
y_nom = 4 * delta_nom * (z / d_gap) * (1 - z / d_gap)
y_max = 4 * delta_max * (z / d_gap) * (1 - z / d_gap)

plt.rcParams['savefig.dpi'] = 300
fig, ax = plt.subplots(figsize=(9, 5.8), dpi=100)

# 1. Radial exclusion zone (Keep-Out Cylinder: |r| <= 1.50 mm)
ax.axhspan(-r_safety, r_safety, color='#eceff1', alpha=0.50, zorder=0)
ax.axhline(r_safety, color='#b71c1c', linestyle='--', linewidth=1.4, zorder=3,
           label=r'Radial Keep-Out Boundary ($r_{\mathrm{safety}} = \pm 1.50\ \mathrm{mm},\ \mathrm{SF}=3.0$)')
ax.axhline(-r_safety, color='#b71c1c', linestyle='--', linewidth=1.4, zorder=3)

# 2. Longitudinal symmetry axis (r = 0)
ax.axhline(0, color='#607d8b', linestyle='-.', linewidth=1.0, zorder=1,
           label=r'Longitudinal Symmetry Axis ($r = 0$)')

# 3. Physical envelope of the nominal filament (band thickness 2*rc_nom)
ax.fill_between(z, y_nom - rc_nom, y_nom + rc_nom, color='#90a4ae', alpha=0.45, zorder=2,
                label=r'Nominal Plasma Core ($r_c = 75\ \mu\mathrm{m}$)')

# 4. Parabolic arc trajectory curves
ax.plot(z, y_diff, color='#455a64', linestyle=':', linewidth=1.5, zorder=4,
        label=r'Diffuse Arc ($\delta_{\max} = 0.18\ \mathrm{mm},\ r_c = 100\ \mu\mathrm{m}$)')
ax.plot(z, y_nom, color='#111111', linestyle='-', linewidth=2.0, zorder=5,
        label=r'Nominal Kink Arc ($\delta_{\max} = 0.32\ \mathrm{mm},\ \theta_{\mathrm{inc}} = 38.1^\circ$)')
ax.plot(z, y_max, color='#d84315', linestyle='--', linewidth=1.7, zorder=4,
        label=r'Tightly Pinched Worst Case ($\delta_{\max} = 0.45\ \mathrm{mm},\ r_{\mathrm{env}} = 0.51\ \mathrm{mm}$)')
ax.legend(fontsize=9)

# 5. Real electrode profiles
# Rogowski Cathode (z <= 0)
ax.plot(z_rog, r_rog, color='#1d3557', lw=2.4, zorder=6)
ax.plot(z_rog, -r_rog, color='#1d3557', lw=2.4, zorder=6)
ax.plot([0, 0], [-r_rog_base, r_rog_base], color='#1d3557', lw=1.6, zorder=6)
ax.fill_between(z_rog, -r_rog, r_rog, color='#cfd8dc', alpha=0.55, zorder=1)

# Asymmetric Anode (z >= d_gap) with micro-orifice lips
ax.plot(z_asym, r_asym, color='#263238', lw=2.4, zorder=6)
ax.plot(z_asym, -r_asym, color='#263238', lw=2.4, zorder=6)
ax.scatter([d_gap, d_gap], [r_ori, -r_ori], color='#6a1b9a', s=32, zorder=8)

# Clear labels for both real electrodes
ax.text(-0.17, 1.15, 'Rogowski Cathode\nNozzle ($z \\leq 0$)', fontsize=9,
        fontweight='bold', ha='center', color='#1d3557',
        bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor='none', alpha=0.85))
ax.text(d_gap + 0.25, 1.05, 'Asymmetric\nHollow\nAnode ($z \\geq d$)', fontsize=9,
        fontweight='bold', ha='center', color='#263238',
        bbox=dict(boxstyle='round,pad=0.25', facecolor='white', edgecolor='none', alpha=0.85))

ax.annotate(f'Bethe Orifice Lip\n($r_{{ori}} = {r_ori:.3f}$ mm)',
            xy=(d_gap, r_ori), xytext=(d_gap + 0.04, 0.55),
            arrowprops=dict(arrowstyle='->', color='#6a1b9a', lw=1.0),
            fontsize=9, color='#6a1b9a', fontweight='bold')

# 6. Clean dimension markers (without overlapping dashed lines)
z_mid = d_gap / 2
ax.annotate('', xy=(z_mid, delta_nom), xytext=(z_mid, 0),
            arrowprops=dict(arrowstyle='<->', color='#111111', lw=1.3), zorder=7)
# Maximum sag label (below the r = 0 axis, in the designated lower gap)
ax.text(z_mid, -0.10, r'$\delta_{\max} = 0.32\ \mathrm{mm}$',
        fontsize=9, fontweight='bold', color='#111111',
        ha='center', va='top', zorder=8)

# Maximum envelope point (r_env = 0.51 mm)
ax.plot(z_mid, r_env, marker='o', markersize=4.5, color='#d84315', zorder=7)
ax.annotate(r'Worst-case envelope $r_{\mathrm{env}} = 0.51\ \mathrm{mm}$',
            xy=(z_mid, r_env), xytext=(z_mid - 0.10, 0.78),
            arrowprops=dict(arrowstyle='->', color='#d84315', lw=1.0),
            fontsize=9, color='#bf360c', fontweight='bold', zorder=8)

# Incidence angle tangent at z = 0 (38.1 deg)
z_tan = np.linspace(0, 0.36, 50)
y_tan = (4 * delta_nom / d_gap) * z_tan
ax.plot(z_tan, y_tan, color='#37474f', linestyle=':', linewidth=1.2, zorder=5)
# Incidence angle text (in the designated upper-left gap)
ax.text(0.04, 0.30, r'$\theta_{\mathrm{inc}} = 38.1^\circ$',
        fontsize=9, fontweight='bold', color='#263238',
        ha='left', va='bottom', zorder=8)

# 7. Physical parameters callout box (free lower half-plane)
info_box = (
    "MHD Plasma & Confinement Parameters ($t_{\\mathrm{impact}} = 383\\ \\mathrm{ns}$)\n"
    "$d = 1.6315\\ \\mathrm{mm}$ | $I_{\\mathrm{rms}} \\approx 165\\ \\mathrm{A}$ ($I_{\\mathrm{peak}} = 334.9\\ \\mathrm{A}$)\n"
    "$\\lambda_D \\approx 9.10\\ \\mathrm{nm} \\ll d$ | $P_{\\mathrm{mag}} = 77.0\\ \\mathrm{kPa}$ | $v_\\perp = 2.51\\ \\mathrm{mm}/\\mu\\mathrm{s}$\n"
    "Nominal Arc Length: $L_{\\mathrm{arc}} = 1.79\\ \\mathrm{mm}$ ($+9.8\\%$)"
)
ax.text(0.50, 0.13, info_box, transform=ax.transAxes, fontsize=9,
        verticalalignment='bottom', horizontalalignment='center',
        bbox=dict(boxstyle='round,pad=0.45', facecolor='white', edgecolor='#b0bec5', alpha=0.96),
        zorder=8)

# Axes, limits, and grid
ax.set_xlim(-0.46, d_gap + 0.48)
ax.set_ylim(-1.72, 2.22)
ax.set_xlabel(r'Axial Inter-Electrode Coordinate $z\ (\mathrm{mm})$', fontsize=10, fontweight='bold')
ax.set_ylabel(r'Transverse Radial Deflection $r\ (\mathrm{mm})$', fontsize=10, fontweight='bold')
ax.grid(True, linestyle='-', linewidth=0.5, color='#cfd8dc', alpha=0.8)
ax.tick_params(labelsize=9)

# Compact upper legend
leg = ax.legend(loc='upper center', bbox_to_anchor=(0.5, 0.99), ncol=2, fontsize=9,
                framealpha=0.98, edgecolor='#b0bec5')
leg.set_zorder(10)

plt.tight_layout()
plt.show()