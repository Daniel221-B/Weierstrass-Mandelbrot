# Função de Weierstrass-Mandelbrot

Calcula e visualiza a função fractal de Weierstrass-Mandelbrot para dois intervalos distintos, evidenciando sua autossimilaridade e a convergência da série.

---

## Fundamentação matemática

A função de Weierstrass-Mandelbrot é definida por:

```
f(x) = Σ (1 - cos(π·x·aⁱ)) / a^((2-D)·i),   i = 1, 2, ..., n
```

| Parâmetro | Valor | Descrição |
|---|---|---|
| `n` | `1000` | Número de termos da série |
| `D` | `1,5` | Dimensão fractal (`1 < D < 2`) |
| `a` | `2` | Base da série (razão geométrica) |
| `pts` | `1001` | Pontos no eixo x |

A dimensão fractal `D` controla a "rugosidade" da curva: quanto mais próximo de `2`, mais irregular e preenchida no plano a função se torna. A função é contínua em todo o domínio, mas não é diferenciável em nenhum ponto.

---

## Requisitos

- Python 3.x
- NumPy
- Matplotlib

Instalação das dependências:

```bash
pip install numpy matplotlib
```

---

## Como executar

```bash
python weierstrass.py
```

---

## Saídas

| Arquivo | Descrição |
|---|---|
| `Weierstrass-Mandelbrot.dat` | Pares `(x, f(x))` no intervalo `[0, 2π]`, 10 casas decimais |
| `Weierstrass-Mandelbrot2.dat` | Pares `(x, f(x))` no intervalo `[0, 4π]`, 10 casas decimais |
| `weierstrass_mandelbrot.png` | Gráfico com quatro painéis, fundo escuro, 150 dpi |

---

## Estrutura do gráfico

**Painel superior esquerdo** — Curva completa em `[0, 2π]`:  
Exibe o comportamento geral da função no primeiro intervalo, em violeta.

**Painel superior direito** — Curva completa em `[0, 4π]`:  
Mesmo comportamento, domínio dobrado, em azul — útil para comparar a escala.

**Painel inferior esquerdo** — Zoom em `[0, π/4]`:  
Ilustra a **autossimilaridade**: o fragmento ampliado reproduz a estrutura visual da curva completa, propriedade característica dos fractais.

**Painel inferior direito** — Convergência em `x = 1`:  
Mostra como o valor `f(1)` evolui à medida que o número de termos cresce de `1` a `200`, evidenciando a estabilização da soma infinita.

---

## Implementação vetorizada

O cálculo é feito com broadcasting NumPy, sem loops Python sobre os pontos `x`:

```
i    → shape (n, 1)
x    → shape (1, pts)
aⁱ   → shape (n, 1)   (broadcast com x → n, pts)
soma → shape (pts,)    (redução ao longo do eixo 0)
```

Isso torna o cálculo dos 1000 termos sobre 1001 pontos significativamente mais rápido do que uma abordagem iterativa.

---

## Propriedades do fractal

- **Contínua, mas em nenhum ponto diferenciável** — não possui tangente definida em lugar algum.
- **Autossimilar** — qualquer subintervalo ampliado reproduz a estrutura global.
- **Dimensão fractal `D = 1,5`** — intermediária entre uma curva (`D = 1`) e uma superfície plana (`D = 2`).
