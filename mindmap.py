from manim import *
import numpy as np

BG = "#101820"
WHT = "#FFFFFF"
YEL = "#FFD60A"

GOLDEN_ANGLE = np.pi * (3 - np.sqrt(5))  # 137.5 degrees in radians


# ----------------------------------------------------------------------------
# Shape helpers
# ----------------------------------------------------------------------------
def scallop(w, h):
    """Cloud-like scalloped ellipse."""
    bumps = int(max(10, (w + h) * 3.2))

    def f(t):
        r = 0.91 + 0.09 * abs(np.sin(bumps * t / 2))
        return np.array([w / 2 * r * np.cos(t), h / 2 * r * np.sin(t), 0])

    return ParametricFunction(f, t_range=[0, TAU, 0.015], use_smoothing=False)


def make_shape(kind, content, r=1.0):
    pw, ph = content.width, content.height
    if kind == "cloud":
        return scallop(pw * 1.45 + 0.55, ph * 1.6 + 0.55)
    if kind == "box":
        return Rectangle(width=pw + 0.55, height=ph + 0.4)
    if kind == "rbox":
        return RoundedRectangle(
            corner_radius=0.22, width=pw + 0.6, height=ph + 0.45
        )
    if kind == "golden":
        h = max(ph + 0.5, (pw + 0.5) / 1.618)
        return Rectangle(width=h * 1.618, height=h)
    if kind == "circle":
        return Circle(radius=r)
    if kind == "hex":
        return (
            RegularPolygon(n=6)
            .stretch_to_fit_width(pw + 1.0)
            .stretch_to_fit_height(ph + 0.9)
        )
    if kind == "diamond":
        w, h = pw * 1.9 + 0.3, ph * 2.2 + 0.2
        return Polygon(
            [w / 2, 0, 0], [0, h / 2, 0], [-w / 2, 0, 0], [0, -h / 2, 0]
        )
    raise ValueError(kind)


def edge_point(cache, toward):
    """Point on a node's outline where a line towards `toward` leaves it."""
    c, pts = cache
    d = toward - c
    d = d / np.linalg.norm(d)
    best, best_off = None, 1e9
    for p in pts:
        v = p - c
        if np.dot(v, d) <= 0:
            continue
        off = abs(v[0] * d[1] - v[1] * d[0])
        if off < best_off:
            best_off, best = off, p
    return best


# ----------------------------------------------------------------------------
# Node specification: id -> (shape, label, position, colour)
# ----------------------------------------------------------------------------
NODES = {
    # botanical branch
    "phyl":   ("cloud",   "Phyllotaxis",              (-5.6, 3.0),  WHT),
    "hof":    ("cloud",   "Hofmeister's\nRule",       (-5.6, 1.55), WHT),
    "disc":   ("cloud",   "Disc packing\nrule",       (-3.2, 3.0),  WHT),
    "fibsm":  ("box",     "Fibonacci sequence",       (-0.5, 3.2),  YEL),
    "gang":   ("rbox",    "Golden angle (137.5°)",    (-0.5, 1.95), YEL),
    "vogel":  ("cloud",   "Vogel's\nmodel",           (2.8, 3.0),   WHT),
    "spir":   ("cloud",   "Spirals in\nsunflower",    (5.6, 3.0),   WHT),
    # golden core
    "phi":    ("cloud",   "φ → golden\nratio",        (-2.5, 0.7),  YEL),
    "grect":  ("golden",  "golden\nrectangle",        (-5.0, 0.35), YEL),
    "fibc":   ("cloud",   "Fibonacci\nsequence",      (0.2, 0.2),   YEL),
    # irrationality branch
    "cfrac":  ("box",     "Continued\nfractions",     (3.0, 0.9),   WHT),
    "recur":  ("box",     "Recurrence\nrelations",    (3.0, -0.5),  WHT),
    "conv":   ("rbox",    "Convergents",              (3.0, -1.6),  WHT),
    "err":    ("diamond", "Error",                    (3.0, -2.8),  WHT),
    "diff":   ("box",     "different\npossible angles", (5.6, 1.6), WHT),
    "noble":  ("rbox",    "Noble numbers",            (5.6, 0.4),   WHT),
    "hurw":   ("hex",     "Hurwitz\ntheorem",         (5.6, -1.0),  YEL),
    "ext":    ("rbox",    "φ : extremum\nof irrationality", (5.6, -2.6), YEL),
    # logic branch
    "expo":   ("circle",  None,                       (-3.0, -0.8), YEL),
    "divis":  ("cloud",   "divisibility\nproperty",   (0.3, -1.4),  WHT),
    "matiy":  ("cloud",   "Matiyasevich's\ncontribution", (-1.5, -2.1), WHT),
    "dprm":   ("hex",     "DPRM\ntheorem",            (-4.6, -2.4), YEL),
    "halt":   ("cloud",   "Halting\nProblem",         (-6.0, -0.85), WHT),
    "hilb":   ("cloud",   "Hilbert's 10th problem\nis unsolvable", (-1.6, -3.3), YEL),
}

# stage -> (node ids, edges)
# edge = (from, to, options)
STAGES = [
    (   # phyllotaxis
        ["phyl", "hof", "disc", "fibsm", "gang", "vogel", "spir"],
        [("phyl", "hof", {}), ("phyl", "disc", {}),
         ("disc", "fibsm", {}), ("disc", "gang", {}),
         ("vogel", "fibsm", {"curve": 0.25}), ("vogel", "gang", {}),
         ("vogel", "spir", {})],
    ),
    (   # golden core
        ["phi", "grect", "fibc"],
        [("gang", "phi", {}), ("phi", "grect", {}),
         ("phi", "fibc", {"double": True})],
    ),
    (   # irrationality / continued fractions
        ["cfrac", "recur", "conv", "err", "diff", "noble", "hurw", "ext"],
        [("gang", "cfrac", {"curve": -0.2}), ("fibc", "cfrac", {}),
         ("fibc", "recur", {}), ("recur", "conv", {}), ("conv", "err", {}),
         ("spir", "diff", {}), ("diff", "noble", {}), ("noble", "hurw", {}),
         ("err", "hurw", {"curve": 0.3}), ("hurw", "ext", {})],
    ),
    (   # logic
        ["expo", "divis", "matiy", "dprm", "halt", "hilb"],
        [("fibc", "expo", {}), ("fibc", "divis", {}),
         ("divis", "matiy", {}), ("expo", "matiy", {}),
         ("matiy", "dprm", {}), ("halt", "dprm", {}),
         ("dprm", "hilb", {"heavy": True})],
    ),
]


class MindMap(Scene):
    def construct(self):
        self.camera.background_color = BG
        self.nodes, self.cache = {}, {}

        self.build_backdrop()
        self.build_nodes()

        for ids, edges in STAGES:
            self.reveal(ids, edges)

        hub = self.nodes["fibc"]
        self.play(Indicate(hub, color=YEL, scale_factor=1.12),
                  Flash(hub.get_center(), color=YEL, flash_radius=1.2,
                        line_length=0.25, num_lines=16),
                  run_time=1.6)
        self.wait(3)

    # ------------------------------------------------------------------
    def build_backdrop(self):
        """Faint Vogel sunflower disc (golden angle) + golden spiral."""
        dots = VGroup()
        for n in range(1, 260):
            r = 0.27 * np.sqrt(n)
            th = n * GOLDEN_ANGLE
            dots.add(Dot(r * np.array([np.cos(th), np.sin(th), 0]),
                         radius=0.035 + 0.00009 * n, color=YEL))
        dots.set_opacity(0.11).move_to(ORIGIN)

        phi = (1 + np.sqrt(5)) / 2
        b = np.log(phi) / (PI / 2)
        spiral = ParametricFunction(
            lambda t: np.array([0.12 * np.exp(b * t) * np.cos(t),
                                0.12 * np.exp(b * t) * np.sin(t), 0]),
            t_range=[0, 4.3 * PI, 0.03], color=WHT, stroke_width=2,
        ).set_opacity(0.09)
        spiral.move_to(self.pos("fibc"))

        self.play(LaggedStart(*[FadeIn(d, scale=0.3) for d in dots],
                              lag_ratio=0.004), run_time=2.5)
        self.play(Create(spiral), run_time=1.5)
        self.backdrop = VGroup(dots, spiral)

    def pos(self, key):
        x, y = NODES[key][2]
        return np.array([x, y, 0])

    def build_nodes(self):
        for key, (kind, label, (x, y), col) in NODES.items():
            if key == "expo":
                content = VGroup(
                    Text("Exponential\nrelation", font_size=19, color=col,
                         line_spacing=0.8),
                    MathTex(r"F_n=\frac{\varphi^n}{\sqrt{5}}", color=col)
                    .scale(0.85),
                ).arrange(DOWN, buff=0.12)
                shape = make_shape("circle", content, r=1.0)
            else:
                content = Text(label, font_size=20, color=col,
                               line_spacing=0.8)
                shape = make_shape(kind, content)

            shape.set_stroke(col, 2.8).set_fill(col, 0.08)
            group = VGroup(shape, content).move_to([x, y, 0])
            self.nodes[key] = group

            pts = [shape.point_from_proportion(a)
                   for a in np.linspace(0, 1, 260, endpoint=False)]
            self.cache[key] = (shape.get_center(), pts)

    def make_edge(self, a, b, opt):
        ca, cb = self.cache[a], self.cache[b]
        s = edge_point(ca, cb[0])
        e = edge_point(cb, ca[0])
        col = NODES[a][3]
        kw = dict(color=col, stroke_width=2.6, tip_length=0.2)

        if opt.get("heavy"):
            return Arrow(s, e, buff=0.08, color=YEL, stroke_width=9,
                         tip_length=0.38, max_tip_length_to_length_ratio=0.4)
        if opt.get("double"):
            return DoubleArrow(s, e, buff=0.06, **kw)
        if opt.get("curve"):
            return CurvedArrow(s, e, angle=opt["curve"], **kw)
        return Arrow(s, e, buff=0.06, max_tip_length_to_length_ratio=0.25,
                     **kw)

    def reveal(self, ids, edges):
        groups = [self.nodes[i] for i in ids]
        self.play(
            LaggedStart(*[FadeIn(g, scale=0.6) for g in groups],
                        lag_ratio=0.18),
            run_time=0.45 * len(groups) + 0.6,
        )
        arrows = [self.make_edge(a, b, o) for a, b, o in edges]
        self.play(LaggedStart(*[Create(a) for a in arrows], lag_ratio=0.15),
                  run_time=0.4 * len(arrows) + 0.6)
        self.wait(0.4)
