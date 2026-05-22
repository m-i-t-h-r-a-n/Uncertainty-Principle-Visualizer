# type: ignore
'''
Single source of truth for all visual constants in the uncertainty principle visualizer.

Constants
---------
COLOR_BACKGROUND   : near-black with blue tint — figure and panel backgrounds
COLOR_SURFACE      : slightly lighter — metric card surfaces
COLOR_BORDER       : subtle border between panels and cards
COLOR_BORDER_DIM   : dimmer borders for section dividers
COLOR_GRID         : grid dot color inside main panel

COLOR_POSITION     : soft cyan — position cloud, σ_x label, slider
COLOR_MOMENTUM     : yellow — momentum arrows, σ_p label
COLOR_NEUTRAL      : green — hyperbola curve, σ_x·σ_p product
COLOR_TEXT         : white — reserved, rarely used directly
COLOR_TEXT_DIM     : dim — secondary labels, metric names
COLOR_TEXT_GHOST   : very dim — section labels, annotations
COLOR_TEXT_DEAD    : almost invisible — footer text, minor hints
COLOR_AXIS         : axis lines inside plots

FONT_FAMILY        : monospace throughout
FONT_SIZE_SECTION  : section labels (uppercase, letter-spaced)
FONT_SIZE_LABEL    : metric names, slider labels
FONT_SIZE_VALUE    : large metric values (σ_x, σ_p)
FONT_SIZE_VALUE_SM : medium metric values (product)
FONT_SIZE_READOUT  : small readout values (ℏ/2 bound)
FONT_SIZE_ANNOT    : annotations on main panel (2σ_x, 2σ_p)
FONT_SIZE_CORNER   : corner info text
FONT_SIZE_FOOTER   : bottom footer text

FIGURE_SIZE        : (width, height) in inches
FIGURE_DPI         : dots per inch
HBAR               : reduced Planck constant in natural units

CLOUD_N_POINTS     : number of dots in the probability cloud
CLOUD_DOT_SIZE_MAX : size of dots at peak probability
CLOUD_DOT_SIZE_MIN : size of dots at minimum probability
CLOUD_ALPHA_MAX    : opacity at peak probability
CLOUD_ALPHA_MIN    : opacity at minimum probability

ARROW_N            : number of momentum arrows sampled
ARROW_MAX_FRACTION : max arrow length as fraction of panel width
ARROW_ALPHA_MIN    : minimum arrow opacity
ARROW_ALPHA_MAX    : maximum arrow opacity
ARROW_Y_SCATTER    : max vertical displacement from reference line
ARROW_BODY_WIDTH   : shaft width in axes fraction
ARROW_HEAD_WIDTH   : head width in y data coordinates
'''

# ─── Colors ───────────────────────────────────────────────────────────────────
COLOR_BACKGROUND   = '#050508'   # near-black with slight blue tint — figure bg
COLOR_SURFACE      = '#080810'   # slightly lighter — panel surfaces, metric cards
COLOR_BORDER       = '#0f0f18'   # subtle borders between panels and cards
COLOR_BORDER_DIM   = '#0d0d12'   # dimmer borders for section dividers
COLOR_GRID         = '#08080f'   # grid lines inside main panel

COLOR_POSITION     = '#9EDBE2'   # soft cyan — position cloud, σ_x label, slider
COLOR_MOMENTUM     = '#FFE066'   # yellow — momentum arrows, σ_p label
COLOR_NEUTRAL      = '#00FF88'   # green — hyperbola curve, σ_x·σ_p product
COLOR_TEXT         = '#FFFFFF'   # white — reserved, rarely used directly
COLOR_TEXT_DIM     = '#9898b8'   # secondary labels, metric names
COLOR_TEXT_GHOST   = '#606078'   # section labels, annotations
COLOR_TEXT_DEAD    = '#454560'   # footer text, minor hints
COLOR_AXIS         = '#0f0f18'   # axis lines inside plots

# ─── Typography ───────────────────────────────────────────────────────────────
FONT_FAMILY        = 'monospace'
FONT_SIZE_SECTION  = 7      # section labels (uppercase, letter-spaced)
FONT_SIZE_LABEL    = 8      # metric names, slider labels
FONT_SIZE_VALUE    = 15     # large metric values (σ_x, σ_p)
FONT_SIZE_VALUE_SM = 13     # medium metric values (product)
FONT_SIZE_READOUT  = 10     # small readout values (ℏ/2 bound)
FONT_SIZE_ANNOT    = 7.5    # annotations on main panel (2σ_x, 2σ_p)
FONT_SIZE_CORNER   = 7.5    # corner info text
FONT_SIZE_FOOTER   = 7      # bottom footer text

# ─── Figure ───────────────────────────────────────────────────────────────────
FIGURE_SIZE        = (16, 9)
FIGURE_DPI         = 100

# ─── Physics ──────────────────────────────────────────────────────────────────
HBAR = 1

# ─── Probability Cloud ────────────────────────────────────────────────────────
CLOUD_N_POINTS      = 1000      # number of dots in the cloud
CLOUD_DOT_SIZE_MAX  = 80        # size of dots at peak probability
CLOUD_DOT_SIZE_MIN  = 5         # size of dots at minimum probability
CLOUD_ALPHA_MAX     = 1.0       # opacity at peak probability
CLOUD_ALPHA_MIN     = 0.02      # opacity at minimum probability

# ─── Momentum Arrows ──────────────────────────────────────────────────────────
ARROW_N            = 9          # number of arrows sampled
ARROW_MAX_FRACTION = 0.7        # max arrow length as fraction of panel width
ARROW_ALPHA_MIN    = 0.4        # minimum arrow opacity
ARROW_ALPHA_MAX    = 0.95       # maximum arrow opacity
ARROW_Y_SCATTER    = 0.12       # max vertical displacement from reference line
ARROW_BODY_WIDTH   = 0.007      # shaft width in axes fraction
ARROW_HEAD_WIDTH   = 0.005      # head width in y data coordinates — keep tiny
