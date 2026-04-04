# type: ignore
'''
PURPOSE
---
Single file for all style data. Includes
 - Colors
 - Typography
 - Figure-related constants
 - Probability cloud constants
 - Momentum arrow constants
 - Layout constants
 - Arrow constants

To change any visual property globally, change it here.
'''

# ─── Colors ───────────────────────────────────────────────────────────────────
COLOR_BACKGROUND  = '#000000'   # pure black — figure and axes backgrounds
COLOR_POSITION    = '#9EDBE2'   # soft cyan — all position-related elements
COLOR_MOMENTUM    = '#FF4500'   # red-orange — all momentum-related elements
COLOR_NEUTRAL     = '#00FF88'   # green — hyperbola, uncertainty boundary
COLOR_TEXT        = '#FFFFFF'   # white — primary text and labels
COLOR_TEXT_DIM    = '#666666'   # grey — secondary labels, axis ticks
COLOR_AXIS        = '#222222'   # very dark grey — axis lines and borders

# ─── Typography ───────────────────────────────────────────────────────────────
FONT_FAMILY       = 'monospace'
FONT_TITLE        = 16
FONT_LABEL        = 11
FONT_READOUT      = 13
FONT_TICK         = 9

# ─── Figure ───────────────────────────────────────────────────────────────────
FIGURE_SIZE       = (16, 9)
FIGURE_DPI        = 100

# ─── Probability Cloud ────────────────────────────────────────────────────────
CLOUD_DOT_SIZE_MAX  = 80        # size of dots at peak probability
CLOUD_DOT_SIZE_MIN  = 5         # size of dots at minimum probability
CLOUD_ALPHA_MAX     = 1.0       # opacity at peak probability
CLOUD_ALPHA_MIN     = 0.02      # opacity at minimum probability
CLOUD_N_POINTS      = 1000      # number of dots in the cloud

# ─── Momentum Arrow ───────────────────────────────────────────────────────────
ARROW_WIDTH         = 0.003
ARROW_HEAD_WIDTH    = 0.02
ARROW_HEAD_LENGTH   = 0.015

# ─── Layout Fractions (of total figure width) ─────────────────────────────────
PANEL_LEFT_FRACTION  = 0.30     # data + controls panel
PANEL_RIGHT_FRACTION = 0.68     # main visualization panel
PANEL_GAP            = 0.02     # gap between panels

# ─── Arrow Normalization ──────────────────────────────────────────────────────
SIGMA_P_MIN      = 0.10      # corresponds to sigma_x = 5.0
SIGMA_P_MAX      = 1.00      # corresponds to sigma_x = 0.5
ARROW_MAX_FRACTION = 0.45    # max fraction of panel width
ARROW_Y          = 0.08      # y position above reference line