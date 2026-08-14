from manim import *

# ---------- VISUAL THEME ----------
# macOS: Helvetica Neue gives a much cleaner 3Blue1Brown-like sans-serif look.
# If your Mac somehow cannot find it, change this one line to "Arial".
FONT = "Helvetica Neue"

BG = "#0E1117"
FG = "#F5F7FA"
MUTED = "#8B94A7"
ACCENT = "#58C4DD"      # cyan
ACCENT_2 = "#83C167"    # green
ACCENT_3 = "#FFB86C"    # orange
WARN = "#FC6255"
PURPLE = "#9A72AC"

config.background_color = BG

TITLE_SIZE = 34
SUBTITLE_SIZE = 25
BODY_SIZE = 22
SMALL_SIZE = 18


def title(text: str):
    return Text(
        text,
        font=FONT,
        font_size=TITLE_SIZE,
        color=FG,
        weight=MEDIUM,
    )


def subtitle(text: str):
    return Text(
        text,
        font=FONT,
        font_size=SUBTITLE_SIZE,
        color=FG,
        weight=MEDIUM,
    )


def body(text: str, color=FG, size=BODY_SIZE, weight=NORMAL):
    return Text(
        text,
        font=FONT,
        font_size=size,
        color=color,
        weight=weight,
    )


def pill(text: str, color=ACCENT, width=None, font_size=19):
    t = Text(text, font=FONT, font_size=font_size, color=FG)
    r = RoundedRectangle(
        corner_radius=0.12,
        width=(width or max(1.55, t.width + 0.48)),
        height=max(0.52, t.height + 0.24),
        stroke_color=color,
        stroke_width=1.8,
        fill_color=color,
        fill_opacity=0.10,
    )
    t.move_to(r)
    return VGroup(r, t)


def soft_box(width, height, color=ACCENT, opacity=0.06):
    return RoundedRectangle(
        corner_radius=0.14,
        width=width,
        height=height,
        stroke_color=color,
        stroke_width=1.8,
        fill_color=color,
        fill_opacity=opacity,
    )


def arrow_between(a, b, color=MUTED):
    return Arrow(
        a.get_right(),
        b.get_left(),
        buff=0.14,
        color=color,
        stroke_width=3,
        max_tip_length_to_length_ratio=0.15,
    )


def pad_section(scene, start_time: float, target_seconds: float):
    """Hold the final composition until the narration time is reached."""
    elapsed = scene.renderer.time - start_time
    remaining = target_seconds - elapsed
    if remaining > 0:
        scene.wait(remaining)