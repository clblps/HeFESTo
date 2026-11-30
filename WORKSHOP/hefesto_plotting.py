#Python script to plot, written by ChatGPT 5.0 with detailed instructions from CLB based on existing fortran codes for making phase proportion diagrams.
#To run, from the folder that holds <composition>/T<temperature>: python3 hefesto_plotting.py <composition> <temperature> - example: python3 hefesto_plotting.py dmm 1600
import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Parsing (keep minimal & robust)
# -----------------------------
def parse_fort66(filename: str):
    df = pd.read_csv(filename, sep=r'\s+', comment='#', engine='python')
    # Standardize depth column
    if 'depth' in df.columns and 'Depth' not in df.columns:
        df.rename(columns={'depth': 'Depth'}, inplace=True)
    return df

def parse_fort56(filename: str):
    # fort.56 has 2 header lines; columns are on line 2
    with open(filename, 'r') as f:
        lines = f.readlines()
    colnames = lines[1].strip().split()
    df = pd.read_csv(filename, sep=r'\s+', skiprows=2, names=colnames, engine='python')
    # Standardize depth column
    if 'depth_PREM(km)' in df.columns and 'Depth' not in df.columns:
        df.rename(columns={'depth_PREM(km)': 'Depth'}, inplace=True)
    return df

# -------------------------------------------------------------------------
# Phase order via main.f pointer map. main.f, a fortran code written by LPS
# --------------------------------------------------------------------------
# Master index -> phase name (from the user's comment block)
INDEX_TO_PHASE = {
    1:'plg', 2:'sp', 3:'opx', 4:'c2c', 5:'cpx', 6:'wo', 7:'pwo', 8:'gt', 9:'cpv',
    10:'ol', 11:'wa', 12:'ri', 13:'il', 14:'pv', 15:'ppv', 16:'cf', 17:'nal', 18:'mw',
    19:'qtz', 20:'coes', 21:'st', 22:'apbo', 23:'ky', 24:'neph', 25:'fea', 26:'feg', 27:'fee'
}

# ip arrays from main.f (bottom-to-top stacking order)
# DMM = pyrolite. for HTZ use the same order as DMM
IP_PYROLITE = [19,20,21,22,10,11,12,18,14,15,13,8,16,9,3,4,5,1,2,23,24,17,25,26,27,6,7]
IP_BASALT   = [19,20,18,21,22,10,11,12,14,15,13,8,16,9,3,4,5,1,2,23,24,17,25,26,27,6,7]

def get_phase_order_for_comp(comp: str):
    comp = comp.lower()
    if comp in ('pyrolite', 'dmm', 'htz'):  # user: htz same as dmm (pyrolite)
        return [INDEX_TO_PHASE[i] for i in IP_PYROLITE]
    if comp == 'bas':
        return [INDEX_TO_PHASE[i] for i in IP_BASALT]
    # default to pyrolite ordering if unknown
    return [INDEX_TO_PHASE[i] for i in IP_PYROLITE]

# -------------------------------------------------------
# Phase color rules (named colors, grouped by mineral family)
# -------------------------------------------------------
def phase_colors():
    col = {}

    # Silica polymorphs
    for p in ['qtz', 'coes', 'st', 'apbo', 'cacl']:
        col[p] = 'dimgray'

    # Plagioclase / feldspars (light)
    for p in ['plg', 'pwo', 'wo', 'neph']:
        col[p] = 'lightgray'

    # Aluminum silicates & Al-bearing (distinct from general silica)
    for p in ['ky', 'nal']:
        col[p] = 'mediumpurple'

    # Pyroxenes
    for p in ['opx', 'cpx', 'c2c']:
        col[p] = 'steelblue'

    # Spinel
    col['sp'] = 'brown'

    # Garnet
    col['gt'] = 'red'

    # Olivine + high-P polymorphs
    for p in ['ol', 'wa', 'ri', 'il']:
        col[p] = 'forestgreen'

    # Perovskite family (varying yellow/beige)
    col['pv']  = 'khaki'
    col['ppv'] = 'goldenrod'
    col['cf']  = 'wheat'
    col['cpv'] = 'tan'

    # Iron phases (native iron/allotropes)
    for p in ['fea', 'feg', 'fee']:
        col[p] = 'sienna'

    # Ferropericlase / magnesiowüstite (if present)
    col['mw'] = 'magenta'

    # Fallback for anything unexpected
    return col

# -----------------------------------
# Phase stack with Vs overlay (Depth)
# -----------------------------------
def plot_phase_stack_with_vs(df66, df56, comp, T):
    depth = df66['Depth'].values
    # Grab phases present in df66 (exclude P, Depth, T)
    ignore = set(['Pi','P','Ti','T','Depth'])
    phase_cols = [c for c in df66.columns if c not in ignore]
    # Order per composition, but keep only columns that exist
    desired = get_phase_order_for_comp(comp)
    order = [p for p in desired if p in phase_cols] + [p for p in phase_cols if p not in desired]
    colors = phase_colors()

    # Build stacked plot
    fig, ax = plt.subplots(figsize=(10, 6))
    bottoms = np.zeros_like(depth, dtype=float)
    for name in order:
        vals = df66[name].values
        top = bottoms + vals
        ax.fill_between(depth, bottoms, top,
                        facecolor=colors.get(name, '#aaaaaa'),
                        edgecolor='k', linewidth=1.6)
        # Label at max thickness if significant
        if np.nanmax(vals) > 0.03:
            i_max = int(np.nanargmax(vals))
            band = vals > (0.35 * vals[i_max])   # "significant" around max (tweak factor if needed)
            if band.any():
                # X center: depth weighted by phase thickness
                x_c = np.average(depth[band], weights=vals[band])
                # Y center: midpoint of the stacked band, also weighted by phase thickness
                y_mid_band = 0.5 * (bottoms[band] + top[band])
                y_c = np.average(y_mid_band, weights=vals[band])

                # Clean label (no bbox), centered in the phase
                ax.text(x_c, y_c, name,
                        ha='center', va='center', fontsize=8, clip_on=True)
        bottoms = top

    # Overlay Vs on right Y-axis; X is Depth
    vs_depth = df56['Depth'].values
    vs_values = df56['VS(km/s)'].values
    ax2 = ax.twinx()
    ax2.plot(vs_depth, vs_values, color='blue', linewidth=2, label='Vs (km/s)')
    ax2.set_ylabel('Vs (km/s)', color='red')
    ax2.tick_params(axis='y', labelcolor='black')

    ax.set_xlim(depth.min(), depth.max())
    ax.set_ylim(0, 1.0)
    ax.set_xlabel('Depth (km)')
    ax.set_ylabel('Phase fraction (atomic)')
    ax.set_title(f'Phase proportions — {comp.upper()}, T={T} K')
    fig.tight_layout()
    return fig, ax

# -----------------------------------
# Properties plot: rho, Vs, Vp (4,6,7)
# -----------------------------------
def plot_properties(df56, comp, T):
    depth = df56['Depth'].values
    rho = df56['rho(g/cm^3)'].values  # col 4
    vs  = df56['VS(km/s)'].values     # col 6
    vp  = df56['VP(km/s)'].values     # col 7

    fig, ax1 = plt.subplots(figsize=(10, 6))
    # Left y-axis: velocities
    ax1.plot(depth, vp, label='Vp (km/s)', linewidth=2)
    ax1.plot(depth, vs, label='Vs (km/s)', linewidth=2)
    ax1.set_xlabel('Depth (km)')
    ax1.set_ylabel('Velocity (km/s)')
    ax1.set_xlim(depth.min(), depth.max())

    # Right y-axis: rho
    ax2 = ax1.twinx()
    ax2.plot(depth, rho, label='ρ (g/cm³)', color='black', linewidth=2)
    ax2.set_ylabel('ρ (g/cm³)')

    # Combined legend
    l1, lab1 = ax1.get_legend_handles_labels()
    l2, lab2 = ax2.get_legend_handles_labels()
    ax1.legend(l1 + l2, lab1 + lab2, loc='best', fontsize='small')

    ax1.set_title(f'Properties — {comp.upper()}, T={T} K')
    fig.tight_layout()
    return fig, ax1, ax2

# --------------
# CLI entrypoint
# --------------
if __name__ == '__main__':
    if len(sys.argv) != 3:
        print('Usage: python hefesto_plotting.py <comp> <T>')
        sys.exit(1)

    comp = sys.argv[1]
    T = sys.argv[2]

    base = f'{comp}/T{T}'
    f66 = os.path.join(base, 'fort.66')
    f56 = os.path.join(base, 'fort.56')

    # Parse files
    df66 = parse_fort66(f66)
    df56 = parse_fort56(f56)

    # Plot and save Phase + Vs
    fig1, ax1 = plot_phase_stack_with_vs(df66, df56, comp, T)
    out1 = f'{comp}_{T}_phase_stack.png'
    fig1.savefig(out1, dpi=300, bbox_inches='tight')
    print(f'Saved: {out1}')

    # Plot and save properties
    fig2, ax2, ax3 = plot_properties(df56, comp, T)
    out2 = f'{comp}_{T}_rho_Vs_Vp.png'
    fig2.savefig(out2, dpi=300, bbox_inches='tight')
    print(f'Saved: {out2}')

    # Show both
    plt.show()
