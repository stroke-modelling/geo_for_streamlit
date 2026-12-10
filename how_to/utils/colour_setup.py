"""Functions for sampling colour maps."""
# --- Imports ---
import matplotlib.pyplot as plt
import numpy as np
import cmasher as cmr  # more colour maps


# --- Functions ---
def make_colour_list(
        cmap_name: str = 'viridis',
        n_colours: int = 101,
        remove_white: bool = False,
        vmax: float = 1.0,
        vmin: float = -1.0,
        diverging: bool = True
        ):
    """
    Pick out a list of rgba strings from part of a colour map.

    The sanity checks here work best for diverging colour maps.
    This function checks the relative values of vmin and vmax to
    check whether to use: the full cmap; only the left side or only
    the right side; or a portion of the cmap where the central value
    of the full cmap is not the central value of the portion.
    e.g. full cmap: █▓▒░░▒▓█, portion ▒░░▒▓██

    Inputs
    ------
    cmap_name    - str. Name of colour map to sample. Can use any
                   pyplot or cmasher name. Diverging cmaps work best.
    n_colours    - int. How many colours to sample.
    remove_white - bool. Whether to remove pure white colour from
                   resulting list. Had some unexpected plotly
                   behaviour with white while testing.
    vmax         - float. Maximum value in the plotting range.
    vmin         - float. Minimum value in the plotting range.

    Returns
    -------
    colour_list - list. List of rgba() colour strings from the sampled
                  portion of the cmap for cmap_name.
    """
    # Get colour values:
    try:
        # Matplotlib colourmap:
        cmap = plt.get_cmap(cmap_name)
    except ValueError:
        # CMasher colourmap:
        cmap = plt.get_cmap(f'cmr.{cmap_name}')

    if diverging:
        # Work out which part of the colour map to sample.
        # If vmax is +ve and vmin is -ve, use both halves of the diverging
        # colourmap. If both are +ve, use only the top half.
        if vmin == -vmax:
            # █▓▒░░▒▓█ Sample the full diverging colourmap.
            bmin = 0.0
            bmax = 1.0
        elif np.sign(vmin) == -np.sign(vmax):
            # vmin is -ve, vmax is +ve, but zero is not halfway.
            if np.abs(vmax) > np.abs(vmin):
                # ▒░░▒▓██ Use the full right-hand-side of the cmap
                # and part of the left-hand-side.
                bmax = 1.0
                bmin = 0.5 * (1.0 - (np.abs(vmin) / np.abs(vmax)))
            else:
                # ██▓▒░░▒ Use the full left-hand-side of the cmap
                # and part of the right-hand-side.
                bmin = 0.0
                bmax = 0.5 * (1.0 + (np.abs(vmax) / np.abs(vmin)))
        elif np.sign(vmax) == 0:
            # ██▓▓▒▒░░ Max value is zero. Use only left-hand-side of cmap.
            bmin = 0.0
            bmax = 0.5
        elif np.sign(vmin) == 0:
            # ░░▒▒▓▓██ Min value is zero. Use only right-hand-side of cmap.
            bmin = 0.5
            bmax = 1.0
        elif np.sign(vmax) == -1:
            # ██▓▓▒▒░░ Both vmin and vmax are -ve.
            # Use the left half of the cmap:
            bmin = 0.0
            bmax = 0.5
        elif np.sign(vmax) == 1:
            # ░░▒▒▓▓██ Both vmin and vmax are +ve.
            # Use the right half of the cmap:
            bmin = 0.5
            bmax = 1.0
        else:
            # This shouldn't happen. Use the full cmap.
            bmin = 0.0
            bmax = 1.0
    else:
        # If the colour scale is sequential, use the full cmap.
        bmin = 0.0
        bmax = 1.0

    cbands = np.linspace(bmin, bmax, n_colours)
    colour_list = cmap(cbands)
    # # Convert tuples to strings:
    # Use format_float_positional to stop tiny floats being printed
    # with scientific notation.
    colour_list = np.array([
        'rgba(' +
        # ','.join([f'{np.format_float_positional(c1, precision=100)}'
        ', '.join([f'{int(np.round(c1 * 255, 0))}'
                  for c1 in c]) +
        ')' for c in colour_list
        ])

    if remove_white:
        # Plotly doesn't seem to handle white well so remove it:
        colour_list = [c for c in colour_list if c != 'rgba(1.,1.,1.,1.)']

    return colour_list