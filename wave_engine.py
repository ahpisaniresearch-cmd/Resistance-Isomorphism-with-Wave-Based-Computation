"""
wave_engine.py — Core electromagnetic wave simulation engine.

Physics model:
    Each source is a 2D point emitter producing a circular EM wave.
    The complex electric field from source j at position (x, y) and time t is:

        E_j(x, y, t) = (A_j / sqrt(r_j)) * exp(i * (k * r_j - omega * t + phi_j))

    where:
        r_j     = distance from source j to point (x, y)
        A_j     = source amplitude (complex, encodes Fourier coefficient)
        phi_j   = source phase (set by character value chi_j(x mod m))
        k       = 2*pi / lambda    (wavenumber)
        omega   = 2*pi * c / lambda (angular frequency)

    The 1/sqrt(r) envelope is the correct 2D cylindrical wave falloff
    (far-field asymptote of the Hankel function H_0^(1)(kr)).

    Total field at any point is the superposition: E_total = sum_j E_j.
    This is where computation happens — interference IS the calculation.

Units:
    lambda = 1.0  (wavelength, simulation units)
    c      = 1.0  (wave speed)
    => k   = 2*pi, omega = 2*pi, period T = 1.0

Design:
    Sources are plain dicts: {'pos': [x, y], 'amplitude': complex, 'phase': float}
    The engine never knows what gate is being computed. It just propagates waves.
"""

import numpy as np
from dataclasses import dataclass
from typing import List, Tuple

# ===========================================================================
# Physical constants (simulation units: lambda = c = 1)
# ===========================================================================

WAVELENGTH = 1.0
C = 1.0
K = 2 * np.pi / WAVELENGTH          # wavenumber
OMEGA = 2 * np.pi * C / WAVELENGTH  # angular frequency
PERIOD = WAVELENGTH / C              # temporal period

# Minimum distance to avoid singularity at source centre
R_MIN = 0.05 * WAVELENGTH


# ===========================================================================
# Source definition
# ===========================================================================

@dataclass
class WaveSource:
    """A point emitter of circular EM waves.

    Attributes:
        pos:        (x, y) position in simulation space
        amplitude:  complex amplitude (magnitude and fixed phase from F_hat)
        phase:      additional phase offset (from character evaluation chi_j(x))
        label:      human-readable label for plots
    """
    pos: Tuple[float, float]
    amplitude: complex
    phase: float = 0.0
    label: str = ""

    @property
    def total_complex_amplitude(self) -> complex:
        """Combined amplitude * phase as a single complex number."""
        return self.amplitude * np.exp(1j * self.phase)


# ===========================================================================
# Wave field computation
# ===========================================================================

def compute_field(
    sources: List[WaveSource],
    grid_x: np.ndarray,
    grid_y: np.ndarray,
    t: float = 0.0,
) -> np.ndarray:
    """Compute total complex E field on a 2D grid at time t.

    This is the core physics: each source contributes a cylindrical wave,
    and the total field is their superposition. No gate logic, no shortcuts.

    Args:
        sources:  list of WaveSource objects
        grid_x:   2D meshgrid of x-coordinates
        grid_y:   2D meshgrid of y-coordinates
        t:        time instant

    Returns:
        Complex 2D array of total E field at each grid point.
    """
    E_total = np.zeros_like(grid_x, dtype=complex)

    for src in sources:
        dx = grid_x - src.pos[0]
        dy = grid_y - src.pos[1]
        r = np.sqrt(dx**2 + dy**2)
        r = np.maximum(r, R_MIN)  # clamp to avoid division by zero

        # Cylindrical wave: amplitude / sqrt(r) * exp(i(kr - wt + phi))
        complex_amp = src.total_complex_amplitude
        E_total += (complex_amp / np.sqrt(r)) * np.exp(1j * (K * r - OMEGA * t))

    return E_total


def measure_at_point(
    sources: List[WaveSource],
    point: Tuple[float, float],
    t: float = 0.0,
) -> complex:
    """Measure complex E field at a single detector point.

    This is what a physical detector would measure (via heterodyne detection
    or equivalent). The phase of this complex number encodes the computation
    result.

    Args:
        sources:  list of WaveSource objects
        point:    (x, y) detector position
        t:        time instant

    Returns:
        Complex scalar: the total E field at the detector.
    """
    E = 0.0 + 0.0j
    px, py = point

    for src in sources:
        dx = px - src.pos[0]
        dy = py - src.pos[1]
        r = max(np.sqrt(dx**2 + dy**2), R_MIN)

        complex_amp = src.total_complex_amplitude
        E += (complex_amp / np.sqrt(r)) * np.exp(1j * (K * r - OMEGA * t))

    return E


# ===========================================================================
# Grid construction
# ===========================================================================

def make_grid(
    x_range: Tuple[float, float] = (-5.0, 5.0),
    y_range: Tuple[float, float] = (-5.0, 5.0),
    resolution: int = 400,
) -> Tuple[np.ndarray, np.ndarray]:
    """Create a 2D meshgrid for field computation.

    Args:
        x_range:    (x_min, x_max)
        y_range:    (y_min, y_max)
        resolution: number of grid points per axis

    Returns:
        (grid_x, grid_y) meshgrid arrays.
    """
    x = np.linspace(x_range[0], x_range[1], resolution)
    y = np.linspace(y_range[0], y_range[1], resolution)
    return np.meshgrid(x, y)


# ===========================================================================
# Phase detection (output state readout)
# ===========================================================================

def detect_phase_state(z: complex, q: int) -> int:
    """Detect the q-state output from a complex measurement.

    Divides the complex plane into q equal angular sectors centred on
    the q-th roots of unity, and returns which sector z falls into.
    This is the physical readout: the detector classifies the measured
    phase into the nearest computational state.

    Args:
        z:  measured complex amplitude
        q:  number of computational states

    Returns:
        Integer state in {0, 1, ..., q-1}.
    """
    if abs(z) < 1e-12:
        return 0  # degenerate case: zero amplitude

    measured_phase = np.angle(z)  # in (-pi, pi]
    # State k corresponds to phase 2*pi*k/q
    # Find closest state
    best_state = 0
    best_distance = float('inf')
    for k in range(q):
        target_phase = 2 * np.pi * k / q
        # Angular distance (handle wraparound)
        diff = abs(((measured_phase - target_phase + np.pi) % (2 * np.pi)) - np.pi)
        if diff < best_distance:
            best_distance = diff
            best_state = k

    return best_state


# ===========================================================================
# Source layout helpers
# ===========================================================================

def arrange_sources_arc(
    n_sources: int,
    centre: Tuple[float, float] = (0.0, 0.0),
    radius: float = 3.0,
    arc_start: float = np.pi * 0.6,
    arc_end: float = np.pi * 1.4,
) -> List[Tuple[float, float]]:
    """Place sources evenly along an arc (for visual clarity).

    Args:
        n_sources:  number of source positions
        centre:     centre of the arc
        radius:     arc radius
        arc_start:  start angle (radians, 0 = right)
        arc_end:    end angle

    Returns:
        List of (x, y) positions.
    """
    angles = np.linspace(arc_start, arc_end, n_sources)
    return [
        (centre[0] + radius * np.cos(a), centre[1] + radius * np.sin(a))
        for a in angles
    ]


def arrange_sources_line(
    n_sources: int,
    x: float = -3.0,
    y_range: Tuple[float, float] = (-2.0, 2.0),
) -> List[Tuple[float, float]]:
    """Place sources in a vertical line (phased array style).

    Args:
        n_sources:  number of source positions
        x:          x-coordinate of the line
        y_range:    (y_min, y_max) extent

    Returns:
        List of (x, y) positions.
    """
    ys = np.linspace(y_range[0], y_range[1], n_sources)
    return [(x, y) for y in ys]
