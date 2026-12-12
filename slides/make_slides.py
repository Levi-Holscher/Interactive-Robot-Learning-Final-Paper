"""
Build the final-talk deck: slides/final_talk.pptx (13 slides, ~10 minutes).

    python slides/make_slides.py          (needs python-pptx: pip install python-pptx)

Clips and their poster frames come from slides/media/, made by make_talk_clips.py in the
code repo; the game pictures from figures/. Every number here is from the paper's Table I
and results (see CLAUDE.md for the source files). Speaker notes hold the talking points.
Videos play when clicked in Slide Show.
"""

import os

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_TICK_LABEL_POSITION
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
MEDIA = os.path.join(HERE, "media")
FIG = os.path.join(HERE, "..", "figures")
OUT = os.path.join(HERE, "final_talk.pptx")

# Colours: the game's own night-sky palette, orange = the paper figure's close-up box,
# green = the focus model's rings.
BG = RGBColor(0x0B, 0x0F, 0x1A)
PANEL = RGBColor(0x17, 0x1D, 0x30)
TEXT = RGBColor(0xF2, 0xF4, 0xF8)
MUTED = RGBColor(0xA4, 0xAC, 0xC0)
ORANGE = RGBColor(0xFF, 0x8C, 0x00)
GREEN = RGBColor(0x5B, 0xD3, 0x8A)
BC_GREY = RGBColor(0x7A, 0x84, 0xA0)
HEAD, BODY = "Arial", "Calibri"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def new_slide(notes):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = BG
    s.notes_slide.notes_text_frame.text = notes
    return s


def text(slide, x, y, w, h, runs, size=18, color=TEXT, bold=False, font=BODY,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None, space_after=6):
    """runs: a string, or a list of paragraphs; a paragraph is a string or a list of
    (text, {size, color, bold}) pieces."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    paras = [runs] if isinstance(runs, str) else runs
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(space_after)
        pieces = [(para, {})] if isinstance(para, str) else para
        for t, o in pieces:
            r = p.add_run()
            r.text = t
            r.font.name = o.get("font", font)
            r.font.size = Pt(o.get("size", size))
            r.font.bold = o.get("bold", bold)
            r.font.color.rgb = o.get("color", color)
    return tb


def title(slide, t, sub=None):
    text(slide, 0.6, 0.45, 12.1, 0.8, t, size=34, bold=True, font=HEAD, name="Title")
    if sub:
        text(slide, 0.6, 1.2, 12.1, 0.5, sub, size=17, color=MUTED, name="Subtitle")


def frame(slide, x, y, w, h, color=ORANGE, width=2.25):
    """The deck's motif: a dashed orange frame, like the close-up box in the paper figure."""
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.background()
    r.line.color.rgb = color
    r.line.width = Pt(width)
    r.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    r.shadow.inherit = False
    return r


def panel(slide, x, y, w, h, color=PANEL):
    r = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.adjustments[0] = 0.06
    r.fill.solid()
    r.fill.fore_color.rgb = color
    r.line.fill.background()
    r.shadow.inherit = False
    return r


def picture(slide, path, x, y, h=None, w=None, framed=True):
    pic = slide.shapes.add_picture(path, Inches(x), Inches(y),
                                   height=Inches(h) if h else None, width=Inches(w) if w else None)
    if framed:
        pad = 0.08
        frame(slide, x - pad, y - pad, pic.width / 914400 + 2 * pad, pic.height / 914400 + 2 * pad)
    return pic


def video(slide, name, x, y, h, aspect):
    w = h * aspect
    slide.shapes.add_movie(os.path.join(MEDIA, name + ".mp4"), Inches(x), Inches(y), Inches(w),
                           Inches(h), poster_frame_image=os.path.join(MEDIA, name + ".png"),
                           mime_type="video/mp4")
    pad = 0.08
    frame(slide, x - pad, y - pad, w + 2 * pad, h + 2 * pad)
    return w


def stat(slide, x, y, w, big, label, color=ORANGE, big_size=44):
    text(slide, x, y, w, 0.8, big, size=big_size, bold=True, color=color, font=HEAD)
    text(slide, x, y + 0.85, w, 0.8, label, size=15, color=MUTED)


def compare_slide(clip, heading, notes, caption, left, right, watch):
    """A side-by-side pilot clip with test-field numbers for each side.
    left/right: (name, color, [(big, label), ...])."""
    s = new_slide(notes)
    title(s, heading)
    vw = video(s, clip, 0.7, 1.75, 4.45, 1556 / 812)
    text(s, 0.7, 6.48, vw, 0.6, caption, size=13, color=MUTED)
    x, w = 0.7 + vw + 0.5, 12.73 - (0.7 + vw + 0.5)
    y = 1.75
    for name, color, rows in (left, right):
        text(s, x, y, w, 0.4, name, size=15, bold=True, color=color)
        y += 0.42
        for big, label in rows:
            text(s, x, y, w, 0.5, [[(big, {"size": 24, "bold": True, "color": color,
                                          "font": HEAD}), ("  " + label, {"size": 14,
                                          "color": MUTED})]])
            y += 0.52
        y += 0.2
    text(s, x, y + 0.05, w, 6.85 - y, watch, size=14, color=TEXT)
    return s


def style_chart(chart, colors, legend=True, number_format='0'):
    chart.font.name = BODY
    chart.font.size = Pt(13)
    chart.font.color.rgb = MUTED
    chart.has_legend = legend
    if legend:
        chart.legend.position = XL_LEGEND_POSITION.TOP
        chart.legend.include_in_layout = False
        chart.legend.font.color.rgb = TEXT
        chart.legend.font.size = Pt(14)
    va = chart.value_axis
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = RGBColor(0x2A, 0x31, 0x48)
    va.format.line.fill.background()
    va.tick_labels.font.color.rgb = MUTED
    ca = chart.category_axis
    ca.format.line.color.rgb = RGBColor(0x3A, 0x42, 0x5C)
    ca.tick_labels.font.color.rgb = TEXT
    ca.tick_labels.font.size = Pt(13)
    for series, c in zip(chart.plots[0].series, colors):
        series.invert_if_negative = False
        series.format.fill.solid()
        series.format.fill.fore_color.rgb = c
    plot = chart.plots[0]
    plot.gap_width = 60
    plot.has_data_labels = True
    dl = plot.data_labels
    dl.number_format = number_format
    dl.number_format_is_linked = False
    dl.font.size = Pt(12)
    dl.font.color.rgb = TEXT
    dl.position = XL_LABEL_POSITION.OUTSIDE_END


# ------------------------------------------------------------------ 1. title
s = new_slide(
    "Hi, we're Levi, Muktaka and Adrian. Our project asks whether a robot learner flies "
    "better if people tell it what to pay attention to. (~30 s)")
text(s, 0.8, 2.0, 6.6, 1.8, "Teaching a Pilot Where to Look", size=46, bold=True, font=HEAD)
text(s, 0.8, 3.75, 6.4, 1.2,
     "Human focus marks and corrections for imitation learning in an asteroid game",
     size=20, color=MUTED)
text(s, 0.8, 5.35, 6.4, 0.9,
     [[("Levi Holscher  ·  Muktaka Joshipura  ·  Adrian Kalisz", {"color": TEXT})],
      [("CS 7648 Interactive Robot Learning  ·  Georgia Tech  ·  December 2026", {"size": 14})]],
     size=16, color=MUTED)
picture(s, os.path.join(FIG, "game_full.png"), 8.6, 0.8, h=5.9)

# ------------------------------------------------------------------ 2. the task
s = new_slide(
    "This is one of Muktaka's demonstration runs, played back: no hits, weaving between "
    "asteroids on the way up. The ship rotates and thrusts "
    "(6 actions), 20 ticks a second. Same seed = same asteroid field whatever the player does, "
    "so humans and pilots can be compared on identical fields. Hits don't end a run (1 s of "
    "invulnerability), walls do. State the question at the bottom. (~1 min)")
title(s, "The task: reach the green line, dodge the asteroids")
vw = video(s, "human_demo", 0.7, 1.75, 5.15, 778 / 812)
x = 0.7 + vw + 0.6
rows = [("+1000", "reach the green goal line", GREEN),
        ("−1000", "crash into a side or bottom wall (ends the run)", RGBColor(0xE0, 0x5A, 0x5A)),
        ("−500", "per asteroid hit (the run goes on)", ORANGE)]
for i, (pts, what, c) in enumerate(rows):
    y = 1.85 + i * 0.95
    text(s, x, y, 1.6, 0.7, pts, size=30, bold=True, color=c, font=HEAD)
    text(s, x + 1.75, y + 0.12, 5.0, 0.7, what, size=18)
panel(s, x, 4.95, 12.63 - x, 1.9)
text(s, x + 0.3, 5.12, 12.63 - x - 0.6, 1.6,
     [[("Question", {"color": ORANGE, "bold": True, "size": 15})],
      "If people show the pilot which asteroids matter, and it only sees those, "
      "does it fly better than a pilot that sees all of them?"],
     size=19, anchor=MSO_ANCHOR.MIDDLE)

# ------------------------------------------------------------------ 3. feedback
s = new_slide(
    "The talk is graded partly on how we used feedback, so say this plainly. The proposal "
    "feedback was that one game cannot support general claims about learning. We kept one "
    "game and narrowed the claim instead: an improved approach for this game, tested properly. "
    "(Add any other feedback we acted on.) (~45 s)")
title(s, "What we changed after the proposal feedback")
cols = [("Feedback", "One game can't support general claims about how robots learn.", MUTED),
        ("What we did", "Every claim is about this game only: does human focus improve a "
                        "pilot for this asteroid field?", ORANGE),
        ("How we test it", "100 held-out test fields never used for training or tuning, "
                           "10 pilots per condition, 95% intervals, scripted and random "
                           "baselines, two learners.", GREEN)]
for i, (head, body, c) in enumerate(cols):
    x = 0.6 + i * 4.13
    panel(s, x, 2.0, 3.83, 3.6)
    text(s, x + 0.35, 2.3, 3.2, 0.5, head, size=16, bold=True, color=c)
    text(s, x + 0.35, 2.9, 3.15, 2.6, body, size=20)
    if i < 2:
        a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 3.9), Inches(3.6),
                               Inches(0.17), Inches(0.35))
        a.fill.solid(); a.fill.fore_color.rgb = MUTED; a.line.fill.background()

# ------------------------------------------------------------------ 4. human data
s = new_slide(
    "Two kinds of human data. Demonstrations: people fly with the keyboard. Focus marks: "
    "the marking tool replays a run; pause, click the asteroids that matter for the next "
    "move, ENTER saves (clicked = relevant, every other live asteroid = not). These are "
    "Levi's real marks on this run. Corrections come later with HG-DAgger. (~1 min)")
title(s, "People gave us three kinds of data")
vw = video(s, "marking_tool", 0.7, 1.75, 5.15, 778 / 812)
x = 0.7 + vw + 0.7
items = [("126", "demonstration runs on easy fields (Muktaka), plus 48 recovery runs that "
                 "start near a wall (Levi)", TEXT),
         ("93", "paused frames marked in the tool (shown left): which asteroids matter "
                "for the next move", GREEN),
         ("6,898", "correction ticks: a person takes over the flying pilot (HG-DAgger, "
                   "3 rounds, 60 runs)", ORANGE)]
for i, (big, label, c) in enumerate(items):
    y = 1.8 + i * 1.7
    text(s, x, y, 2.4, 0.9, big, size=44, bold=True, color=c, font=HEAD)
    text(s, x + 2.45, y + 0.12, 12.63 - x - 2.45, 1.3, label, size=17)

# ------------------------------------------------------------------ 5. method
s = new_slide(
    "The pilot never sees pixels. Each tick it gets the ship's state plus 8 numbers for each "
    "of the 20 nearest asteroids, including t* (time of closest approach) and d_min (how close "
    "it will pass). Pruning hides all but 5 of them. The focus model is a logistic regression "
    "trained on the marks; we compare it to two simple rules and random. Then two learners: "
    "behavior cloning copies the demos; HG-DAgger adds the corrections. (~1 min)")
title(s, "How the pilot decides what to see")
picture(s, os.path.join(FIG, "game_pruned.png"), 0.8, 1.8, h=5.0, framed=False)  # has its own border
steps = [("1  Observe", "Ship state + 8 numbers for each of the 20 nearest asteroids "
                        "(position, velocity, size, t*, d_min, gap)", TEXT),
         ("2  Prune to 5",             "Focus model (learned from the marks), or a rule to compare: "
                           "min approach, closest now, random", GREEN),
         ("3  Fly", "Neural-net pilot, 6 actions, trained by behavior cloning or by HG-DAgger "
                    "(human corrections)", ORANGE)]
x0 = 4.55
for i, (head, body, c) in enumerate(steps):
    y = 1.8 + i * 1.72
    panel(s, x0, y, 8.1, 1.4)
    text(s, x0 + 0.35, y + 0.18, 2.2, 1.0, head, size=19, bold=True, color=c,
         anchor=MSO_ANCHOR.MIDDLE)
    text(s, x0 + 2.6, y + 0.18, 5.25, 1.05, body, size=17, anchor=MSO_ANCHOR.MIDDLE)
    if i < 2:
        a = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, Inches(x0 + 4.0), Inches(y + 1.42),
                               Inches(0.3), Inches(0.28))
        a.fill.solid(); a.fill.fore_color.rgb = MUTED; a.line.fill.background()

# ------------------------------------------------------------------ 6. agreement
s = new_slide(
    "Check that the focus model learned what people pick: on held-out frames (5 folds split "
    "by run), how often are ALL the asteroids the person marked among the rule's top k? At "
    "k = 5, the pruning setting, focus keeps every marked rock in 97% of frames. Focus vs min "
    "approach is within noise at this data size. People disagree too: two of us picked the "
    "same rocks in only 4 of 10 frames. (~1 min)")
title(s, "The focus model picks what people pick",
      "Share of held-out frames where every asteroid the person marked is in the rule's top k")
cd = CategoryChartData()
cd.categories = ["top 1", "top 2", "top 3", "top 5"]
cd.add_series("Focus model", (0.51, 0.75, 0.84, 0.97))
cd.add_series("Min approach", (0.50, 0.71, 0.82, 0.93))
cd.add_series("Closest now", (0.34, 0.49, 0.65, 0.81))
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.85),
                        Inches(8.4), Inches(5.0), cd).chart
style_chart(ch, [GREEN, RGBColor(0x5A, 0xB4, 0xFF), BC_GREY], number_format='0%')
ch.value_axis.maximum_scale, ch.value_axis.minimum_scale = 1.0, 0.0
ch.value_axis.tick_labels.number_format = '0%'
ch.value_axis.tick_labels.number_format_is_linked = False
stat(s, 9.5, 2.0, 3.3, "97%", "of frames: focus top 5 holds every marked asteroid", GREEN)
stat(s, 9.5, 3.75, 3.3, "4 / 10", "frames where two of us marked the same asteroids", MUTED,
     big_size=40)
text(s, 9.5, 5.5, 3.3, 1.2, "93 frames from 9 runs; random picks are far lower.",
     size=14, color=MUTED)

# ------------------------------------------------------------------ 7. main result
s = new_slide(
    "Main result, 100 held-out test fields, 10 pilots each. Grey = behavior cloning: seeing "
    "all 20 is best; every pruning rule costs about one extra hit per run and the rules are "
    "within noise. Orange = HG-DAgger: now the rules spread out, focus is best (−273 ± 49, "
    "98% success) and beats seeing all 20 on 9 of 10 pilots (+66 ± 41), in the same order as "
    "agreement with human marks. Caveat: the pruned HG-DAgger rows were run after the main "
    "test with settings fixed beforehand, and reuse corrections collected while the pilot saw "
    "all 20 (we cut separate correction rounds per rule to limit human data collection). "
    "Suggestive, not proof. (~1.5 min)")
title(s, "Focus pays off once the pilot can react",
      "Score on 100 held-out test fields, mean of 10 pilots (higher is better)")
cd = CategoryChartData()
cd.categories = ["All 20", "Focus top 5", "Min approach", "Closest now", "Random"]
cd.add_series("Behavior cloning", (-745, -1073, -1196, -1106, -1220))
cd.add_series("HG-DAgger", (-340, -273, -371, -425, -620))
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.85),
                        Inches(8.4), Inches(5.0), cd).chart
style_chart(ch, [BC_GREY, ORANGE])
ch.value_axis.minimum_scale, ch.value_axis.maximum_scale = -1400, 0
ch.value_axis.major_unit = 200
ch.value_axis.tick_labels.number_format = '0'
ch.value_axis.tick_labels.number_format_is_linked = False
ch.plots[0].data_labels.position = XL_LABEL_POSITION.INSIDE_BASE
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW   # labels below the bars
x = 9.4
text(s, x, 1.95, 3.4, 0.4, "Behavior cloning", size=16, bold=True, color=BC_GREY)
text(s, x, 2.35, 3.4, 1.3, "Seeing all 20 is best. Every rule adds ~1 hit per run "
                           "(2.7 → 3.6–4.1).", size=16)
text(s, x, 3.6, 3.4, 0.4, "HG-DAgger", size=16, bold=True, color=ORANGE)
text(s, x, 4.0, 3.4, 1.6, "Focus is best: −273 ± 49, 98% success. Beats seeing all 20 on "
                          "9 of 10 pilots and random on 10 of 10.", size=16)
text(s, x, 5.75, 3.4, 1.1, "Pruned HG-DAgger rows run after the main test, reusing its "
                           "corrections: suggestive, not proof.", size=13, color=MUTED)

# ------------------------------------------------------------------ 8. corrections
s = new_slide(
    "Why HG-DAgger flies better. Left is behavior cloning seeing everything; right is HG-DAgger "
    "seeing the focus model's 5 (green rings show what each pilot sees, faint outlines what it "
    "doesn't). One example field: 3 hits "
    "vs 2. The numbers: three rounds of corrections took the score from −772 to −273 on the "
    "validation fields. Adding the same number of ordinary demo ticks instead: −798, no "
    "better. So it is the corrections, not more data. Walls fell from 19% to 4% of runs, "
    "hits from 2.76 to 2.37. On the test fields HG-DAgger beats behavior cloning by +406 ± 90, "
    "10 of 10 pilots. (~1.5 min)")
title(s, "Corrections, not more data, make the difference")
vw = video(s, "pilots", 0.7, 1.75, 4.3, 1556 / 812)
text(s, 0.7, 6.25, vw, 0.6, "One validation field, same training seed: behavior cloning "
                            "3 hits, HG-DAgger + focus 2 hits. Green rings = what each pilot sees.",
     size=13, color=MUTED)
x = 0.7 + vw + 0.55
stat(s, x, 1.8, 12.73 - x, "−772 → −273", "score after 3 rounds of corrections (validation)",
     ORANGE, big_size=34)
stat(s, x, 3.35, 12.73 - x, "−798", "same number of extra demo ticks instead: no gain",
     BC_GREY, big_size=34)
stat(s, x, 4.9, 12.73 - x, "19% → 4%", "runs ending in a wall (validation)", GREEN, big_size=34)

# ------------------------------------------------------------------ 8b-8d. how each pilot flies
# Numbers: 100 held-out test fields x 10 pilots (results/final_test.csv and
# final_test_dagger_pruned.csv in the code repo). Clips: one validation field each, 1.5x speed.
compare_slide(
    "cmp_bc_vs_dagger", "Same 5 asteroids, different learner",
    "Both pilots see only the focus model's top 5, so the only difference is how they were "
    "trained. Behavior cloning creeps and drifts and takes 29 s; HG-DAgger weaves straight up "
    "in 9 s. On the test fields: 81% vs 98% reach the goal, winning runs take 37 s vs 22 s. "
    "(~40 s; the clip plays at 1.5x)",
    "One validation field, 1.5x speed: behavior cloning 3 hits in 29 s, HG-DAgger 1 hit in 9 s.",
    ("Behavior cloning + focus", BC_GREY, [("81%", "reach the goal"), ("37 s", "per win"),
                                           ("3.6", "hits per run")]),
    ("HG-DAgger + focus", ORANGE, [("98%", "reach the goal"), ("22 s", "per win"),
                                   ("2.5", "hits per run")]),
    "Test fields, 10 pilots each.")

compare_slide(
    "cmp_bc_all_vs_focus", "Behavior cloning: hiding asteroids costs it",
    "Behavior cloning on the left sees all 20, on the right only the focus top 5. With fewer "
    "asteroids it is slower and takes more hits: about one more hit per run and 11 s longer "
    "per win on the test fields. It hits walls less (18% to 10%) but times out more (1.5% to "
    "9%); with the extra hits the score drops from −745 to −1073. (~40 s)",
    "One validation field, 1.5x speed: all 20 gets 1 hit in 18 s, focus top 5 gets 2 hits in 28 s.",
    ("Sees all 20", BC_GREY, [("2.7", "hits per run"), ("26 s", "per win")]),
    ("Sees focus top 5", GREEN, [("3.6", "hits per run"), ("37 s", "per win")]),
    "Test fields, 10 pilots each. Walls 18% → 10%, time-outs 1.5% → 9%.")

compare_slide(
    "cmp_dagger_all_vs_focus", "HG-DAgger: focus keeps it off the walls",
    "Same comparison for HG-DAgger. Seeing all 20, this pilot heads for the right wall and "
    "crashes at 13.6 s; with the focus top 5 it takes a longer route and reaches the goal with "
    "2 hits. On the test fields, wall crashes drop from 6% to 1.6% with the same number of "
    "hits; that is where focus beats seeing everything (+66 ± 41, 9 of 10 pilots). (~40 s)",
    "One validation field, 1.5x speed: all 20 hits the right wall at 13.6 s; focus top 5 "
    "reaches the goal in 38 s with 2 hits.",
    ("Sees all 20", BC_GREY, [("94%", "reach the goal"), ("5.9%", "hit a wall"),
                              ("2.4", "hits per run")]),
    ("Sees focus top 5", GREEN, [("98%", "reach the goal"), ("1.6%", "hit a wall"),
                                 ("2.5", "hits per run")]),
    "Test fields, 10 pilots each.")

# ------------------------------------------------------------------ 9. takeaways
s = new_slide(
    "Wrap up. Main point: what the pilot sees matters only once it has learned to react; "
    "human attention marks and human corrections work together. Then be honest about the "
    "limits, especially the scripted autopilot that flies straight up: it reaches the goal "
    "every time with 2.1 hits, because hits don't end a run, so on this score no learned "
    "pilot beats it. (~1 min)")
title(s, "Takeaways and limits")
panel(s, 0.6, 1.8, 5.95, 4.4)
text(s, 0.95, 2.1, 5.3, 0.5, "What we found (this game)", size=17, bold=True, color=GREEN)
text(s, 0.95, 2.75, 5.3, 3.3,
     ["Hiding asteroids hurts a pilot that only copies demos.",
      "With human corrections, the focus model's 5 asteroids beat seeing all 20.",
      "Rules rank in the same order as their agreement with people.",
      "Corrections help because they cover near-wall and after-mistake moments the demos "
      "never reach."], size=17, space_after=12)
panel(s, 6.78, 1.8, 5.95, 4.4)
text(s, 7.13, 2.1, 5.3, 0.5, "Limits", size=17, bold=True, color=ORANGE)
text(s, 7.13, 2.75, 5.3, 3.3,
     ["A scripted pilot that ignores asteroids and flies straight up still scores best "
      "(−55): hits don't end a run.",
      "One game, easy fields, few people; 93 marked frames from one marker.",
      "Pruned HG-DAgger pilots were added after the main test and reuse its corrections."],
     size=17, space_after=12)

# ------------------------------------------------------------------ 10. questions
s = new_slide("Thank the audience and take questions. Backup numbers: Table I of the paper.")
text(s, 0.8, 2.6, 6.8, 1.2, "Questions?", size=54, bold=True, font=HEAD)
text(s, 0.8, 3.9, 7.4, 1.4,
     ["Code, data and every number:",
      [("github.com/Levi-Holscher/Asteroids_Interactive_Robot_Learning", {"color": TEXT})]],
     size=16, color=MUTED)
picture(s, os.path.join(FIG, "game_pruned.png"), 8.6, 0.8, h=5.9, framed=False)

prs.save(OUT)
print("wrote", OUT)
