"""
Função de Weierstrass-Mandelbrot
    f(x) = Σ (1 - cos(π·x·aⁱ)) / a^((2-D)·i),  i = 1..n

Gera dois intervalos: [0, 2π] e [0, 4π].
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# ── Parâmetros ────────────────────────────────────────────────────────────────
n   = 1000       # Número de termos da série
D   = 1.5        # Dimensão fractal (1 < D < 2)
a   = 2          # Base da série
pi  = np.pi
pts = 1001       # Número de pontos no eixo x

# ── Função de Weierstrass-Mandelbrot (vetorizada) ─────────────────────────────
def weierstrass_mandelbrot(x_arr, n, a, D):
    """
    Calcula f(x) para cada ponto em x_arr.
    Vetoriza sobre i usando broadcasting: shape (n, len(x_arr)).
    """
    i    = np.arange(1, n + 1)[:, None]        # (n, 1)
    ai   = a ** i                               # aⁱ
    denom = a ** ((2.0 - D) * i)               # a^((2-D)·i)
    terms = (1.0 - np.cos(pi * x_arr * ai)) / denom
    return terms.sum(axis=0)

# ── Cálculo para os dois intervalos ──────────────────────────────────────────
x1 = np.linspace(0, 2 * pi, pts)
f1 = weierstrass_mandelbrot(x1, n, a, D)

x2 = np.linspace(0, 4 * pi, pts)
f2 = weierstrass_mandelbrot(x2, n, a, D)

# ── Arquivos .dat ─────────────────────────────────────────────────────────────
np.savetxt("Weierstrass-Mandelbrot.dat",  np.column_stack((x1, f1)), fmt="%.10f")
np.savetxt("Weierstrass-Mandelbrot2.dat", np.column_stack((x2, f2)), fmt="%.10f")
print("Arquivos .dat gerados.")

# ── Gráfico ───────────────────────────────────────────────────────────────────
BG  = "#08080f"
C1  = "#a78bfa"     # violeta — intervalo 2π
C2  = "#38bdf8"     # azul    — intervalo 4π

fig = plt.figure(figsize=(13, 8), facecolor=BG)
fig.suptitle(
    r"Função de Weierstrass-Mandelbrot  —  $D=1.5$,  $a=2$,  $n=1000$ termos",
    fontsize=13, fontweight="bold", color="white"
)

gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.45, wspace=0.32)

def estiliza(ax, titulo, xlabel, ylabel):
    ax.set_facecolor(BG)
    ax.set_title(titulo, color="white", fontsize=10)
    ax.set_xlabel(xlabel, color="gray", fontsize=9)
    ax.set_ylabel(ylabel, color="gray", fontsize=9)
    ax.tick_params(colors="gray", labelsize=8)
    for spine in ax.spines.values():
        spine.set_edgecolor("#222244")
    ax.grid(True, alpha=0.15, linestyle=":")

# Painel 1 — curva completa [0, 2π]
ax1 = fig.add_subplot(gs[0, 0])
ax1.plot(x1 / pi, f1, color=C1, lw=0.8)
ax1.set_xticks([0, 0.5, 1, 1.5, 2])
ax1.set_xticklabels(["0", "π/2", "π", "3π/2", "2π"])
estiliza(ax1, "Intervalo [0, 2π]", "x", "f(x)")

# Painel 2 — curva completa [0, 4π]
ax2 = fig.add_subplot(gs[0, 1])
ax2.plot(x2 / pi, f2, color=C2, lw=0.8)
ax2.set_xticks([0, 1, 2, 3, 4])
ax2.set_xticklabels(["0", "π", "2π", "3π", "4π"])
estiliza(ax2, "Intervalo [0, 4π]", "x", "f(x)")

# Painel 3 — zoom na autossimilaridade: [0, π/4] vs [0, 2π] (mesmo shape)
ax3 = fig.add_subplot(gs[1, 0])
mask = x1 <= pi / 4
ax3.plot(x1[mask] / pi, f1[mask], color=C1, lw=0.9)
ax3.set_xticks([0, 0.0625, 0.125, 0.1875, 0.25])
ax3.set_xticklabels(["0", "π/16", "π/8", "3π/16", "π/4"])
estiliza(ax3, "Zoom: [0, π/4] — autossimilaridade", "x", "f(x)")

# Painel 4 — convergência: número de termos vs amplitude em x=1
ax4 = fig.add_subplot(gs[1, 1])
termos_range = np.arange(1, 201)
amp = [weierstrass_mandelbrot(np.array([1.0]), t, a, D)[0] for t in termos_range]
ax4.plot(termos_range, amp, color="#f472b6", lw=1.0)
ax4.set_xlabel("número de termos", color="gray", fontsize=9)
ax4.set_ylabel("f(1)", color="gray", fontsize=9)
estiliza(ax4, "Convergência em x = 1", "termos", "f(1)")

plt.savefig("weierstrass_mandelbrot.png", dpi=150, bbox_inches="tight",
            facecolor=BG)
plt.show()
print("Gráfico salvo em 'weierstrass_mandelbrot.png'.")