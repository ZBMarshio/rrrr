import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons, CheckButtons, Button

plt.rcParams["axes.unicode_minus"] = False

L1, L2 = 0.3, 0.2  # meters

PRESETS = {
    "(0, 0)": (0.0, 0.0),
    "(π/2, 0)": (np.pi / 2, 0.0),
    "(0, π/2)": (0.0, np.pi / 2),
}
MODE_LABELS = ["Overlay (3 Presets)", "(0, 0)", "(π/2, 0)", "(0, π/2)", "Free"]


def fk_2r(q1: float, q2: float):
    """Return joint 2 position p2, end-effector tool0 position pe, and yaw."""
    p2 = np.array([L1 * np.cos(q1), L1 * np.sin(q1)])
    yaw = q1 + q2
    pe = p2 + np.array([L2 * np.cos(yaw), L2 * np.sin(yaw)])
    return p2, pe, yaw


def jacobian_cols(p2: np.ndarray, pe: np.ndarray):
    """Return instantaneous tangent directions of tool0 for +Δq1 and +Δq2."""
    j1 = np.array([-pe[1], pe[0]])
    rel = pe - p2
    j2 = np.array([-rel[1], rel[0]])
    return j1, j2


def wrap_pi(angle: float) -> float:
    return float((angle + np.pi) % (2.0 * np.pi) - np.pi)


# ==================== 1. Figure & Axes Layout ====================
fig = plt.figure(figsize=(10.6, 6.8))
fig.canvas.manager.set_window_title("2-Link Planar Arm FK & Direction Prediction")

ax = fig.add_axes([0.06, 0.24, 0.52, 0.68])
ax.set_aspect("equal", adjustable="box")
ax.set_xlim(-0.62, 0.62)
ax.set_ylim(-0.62, 0.62)
ax.set_xticks(np.round(np.arange(-0.6, 0.61, 0.1), 1))
ax.set_yticks(np.round(np.arange(-0.6, 0.61, 0.1), 1))
ax.grid(True, linestyle=":", linewidth=0.8, alpha=0.7)
ax.axhline(0, color="gray", linewidth=0.8, alpha=0.6)
ax.axvline(0, color="gray", linewidth=0.8, alpha=0.6)
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_title("Planar 2R Arm (L1 = 0.3 m, L2 = 0.2 m)", fontsize=11)

# Reference circles: joint 2 orbit and ideal tool0 annulus
theta_full = np.linspace(0, 2 * np.pi, 240)
ax.plot(L1 * np.cos(theta_full), L1 * np.sin(theta_full),
        linestyle="--", color="#94a3b8", linewidth=1.0, zorder=1)
ax.plot((L1 + L2) * np.cos(theta_full), (L1 + L2) * np.sin(theta_full),
        linestyle="-.", color="#cbd5e1", linewidth=1.0, zorder=1)
ax.plot(abs(L1 - L2) * np.cos(theta_full), abs(L1 - L2) * np.sin(theta_full),
        linestyle="-.", color="#cbd5e1", linewidth=1.0, zorder=1)
ax.plot([0], [0], marker="s", color="#1e293b", markersize=7, zorder=5)

# ==================== 2. Overlay Artists (3 Presets) ====================
overlay_styles = [
    ("(0, 0)", "#2563eb", (0.01, -0.055)),
    ("(π/2, 0)", "#ea580c", (0.02, -0.01)),
    ("(0, π/2)", "#16a34a", (0.015, 0.025)),
]
overlay_artists = []
for name, color, (ox, oy) in overlay_styles:
    q1_p, q2_p = PRESETS[name]
    p2, pe, yaw = fk_2r(q1_p, q2_p)
    arm_ln, = ax.plot([0, p2[0], pe[0]], [0, p2[1], pe[1]],
                      color=color, linewidth=3.0, alpha=0.85, zorder=3)
    j2_dot, = ax.plot([p2[0]], [p2[1]], "o", color="white",
                      markeredgecolor=color, markeredgewidth=2.0, markersize=7, zorder=4)
    ee_dot, = ax.plot([pe[0]], [pe[1]], "o", color=color, markersize=7, zorder=5)
    yaw_q = ax.quiver([pe[0]], [pe[1]], [0.065 * np.cos(yaw)], [0.065 * np.sin(yaw)],
                      angles="xy", scale_units="xy", scale=1, color=color,
                      width=0.006, zorder=6)
    lbl = ax.text(pe[0] + ox, pe[1] + oy,
                  f"{name}\n({pe[0]:.1f}, {pe[1]:.1f})",
                  fontsize=8.5, color=color, fontweight="bold")
    overlay_artists.extend([arm_ln, j2_dot, ee_dot, yaw_q, lbl])

# ==================== 3. Active Pose & Prediction Artists ====================
active_arm, = ax.plot([], [], color="#0f172a", linewidth=3.5, zorder=4)
active_j2, = ax.plot([], [], "o", color="white", markeredgecolor="#0f172a",
                     markeredgewidth=2.2, markersize=8, zorder=5)
active_ee, = ax.plot([], [], "o", color="#2563eb", markersize=8, zorder=6)
active_yaw_q = ax.quiver([0], [0], [0], [0], angles="xy", scale_units="xy",
                         scale=1, color="#2563eb", width=0.006, zorder=6)

radial_line, = ax.plot([], [], linestyle=":", color="#dc2626", linewidth=1.2, alpha=0.7, zorder=2)
arc_dq1, = ax.plot([], [], linestyle="--", color="#dc2626", linewidth=1.6, alpha=0.75, zorder=3)
arc_dq2, = ax.plot([], [], linestyle="--", color="#059669", linewidth=1.6, alpha=0.75, zorder=3)
pred_q1 = ax.quiver([0], [0], [0], [0], angles="xy", scale_units="xy",
                    scale=1, color="#dc2626", width=0.007, zorder=7)
pred_q2 = ax.quiver([0], [0], [0], [0], angles="xy", scale_units="xy",
                    scale=1, color="#059669", width=0.007, zorder=8)

active_artists = [active_arm, active_j2, active_ee, active_yaw_q]
pred_artists = [radial_line, arc_dq1, arc_dq2, pred_q1, pred_q2]

# ==================== 4. Side Panel & Bottom Widgets ====================
ax_radio = fig.add_axes([0.63, 0.62, 0.34, 0.30])
ax_radio.set_title("Pose Mode", fontsize=10, loc="left")
radio = RadioButtons(ax_radio, MODE_LABELS, active=0)

ax_check = fig.add_axes([0.63, 0.50, 0.34, 0.10])
check_pred = CheckButtons(
    ax_check,
    ["Show direction pred.\n(+Δq1 red / +Δq2 green)"],
    [True],
)

info_text = fig.text(
    0.63, 0.465, "", va="top", ha="left", fontsize=9.0,
    bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8fafc", edgecolor="#cbd5e1")
)

ax_q1 = fig.add_axes([0.11, 0.125, 0.41, 0.032])
ax_q2 = fig.add_axes([0.11, 0.065, 0.41, 0.032])
ax_dq = fig.add_axes([0.70, 0.125, 0.24, 0.032])

s_q1 = Slider(ax_q1, "q1 (rad)", -np.pi, np.pi, valinit=0.0, valstep=0.01)
s_q2 = Slider(ax_q2, "q2 (rad)", -np.pi, np.pi, valinit=0.0, valstep=0.01)
s_dq = Slider(ax_dq, "Δq (rad)", 0.05, 0.60, valinit=0.30, valstep=0.01)

ax_btn1 = fig.add_axes([0.63, 0.055, 0.16, 0.045])
ax_btn2 = fig.add_axes([0.81, 0.055, 0.16, 0.045])
btn_step1 = Button(ax_btn1, "Step +Δq1")
btn_step2 = Button(ax_btn2, "Step +Δq2")

# Guard flag to prevent recursive widget callbacks
state = {"mode": MODE_LABELS[0], "sync": False}


def update_plot():
    is_overlay = state["mode"] == MODE_LABELS[0]
    show_pred = (not is_overlay) and check_pred.get_status()[0]

    for a in overlay_artists:
        a.set_visible(is_overlay)
    for a in active_artists:
        a.set_visible(not is_overlay)
    for a in pred_artists:
        a.set_visible(show_pred)

    if is_overlay:
        info_text.set_text(
            "Mode: Overlay (3 Presets)\n"
            "- Blue   (0, 0):   J2=(0.3, 0.0), tool0=(0.5, 0.0)\n"
            "- Orange (π/2, 0): J2=(0.0, 0.3), tool0=(0.0, 0.5)\n"
            "- Green  (0, π/2): J2=(0.3, 0.0), tool0=(0.3, 0.2)\n\n"
            "Tip: Select a single preset or drag the\n"
            "sliders to view +Δq1 / +Δq2 predictions."
        )
        fig.canvas.draw_idle()
        return

    q1, q2, dq = s_q1.val, s_q2.val, s_dq.val
    p2, pe, yaw = fk_2r(q1, q2)
    j1, j2 = jacobian_cols(p2, pe)

    active_arm.set_data([0.0, p2[0], pe[0]], [0.0, p2[1], pe[1]])
    active_j2.set_data([p2[0]], [p2[1]])
    active_ee.set_data([pe[0]], [pe[1]])
    active_yaw_q.set_offsets(np.array([[pe[0], pe[1]]]))
    active_yaw_q.set_UVC([0.07 * np.cos(yaw)], [0.07 * np.sin(yaw)])

    dp1 = j1 * dq
    dp2 = j2 * dq

    if show_pred:
        radial_line.set_data([0.0, pe[0]], [0.0, pe[1]])

        r_ee = float(np.linalg.norm(pe))
        ang1 = np.arctan2(pe[1], pe[0])
        t1 = np.linspace(ang1, ang1 + dq, 30)
        arc_dq1.set_data(r_ee * np.cos(t1), r_ee * np.sin(t1))

        t2 = np.linspace(yaw, yaw + dq, 30)
        arc_dq2.set_data(p2[0] + L2 * np.cos(t2), p2[1] + L2 * np.sin(t2))

        pred_q1.set_offsets(np.array([[pe[0], pe[1]]]))
        pred_q1.set_UVC([dp1[0]], [dp1[1]])
        pred_q2.set_offsets(np.array([[pe[0], pe[1]]]))
        pred_q2.set_UVC([dp2[0]], [dp2[1]])

    cross = abs(j1[0] * j2[1] - j1[1] * j2[0])
    sing_note = "\nWarning: Singular (+Δq1 & +Δq2 collinear)" if cross < 1e-3 else ""

    info_text.set_text(
        f"Mode: {state['mode']}\n"
        f"q1 = {q1:+.2f} rad ({np.degrees(q1):+.1f}°)\n"
        f"q2 = {q2:+.2f} rad ({np.degrees(q2):+.1f}°)\n"
        f"J2    = ({p2[0]:+.3f}, {p2[1]:+.3f}) m\n"
        f"tool0 = ({pe[0]:+.3f}, {pe[1]:+.3f}) m\n"
        f"yaw   = {yaw:+.2f} rad ({np.degrees(yaw):+.1f}°)\n\n"
        f"Direction prediction (Δq = {dq:.2f} rad):\n"
        f"- Red   +Δq1 ≈ ({dp1[0]:+.3f}, {dp1[1]:+.3f}) m\n"
        f"- Green +Δq2 ≈ ({dp2[0]:+.3f}, {dp2[1]:+.3f}) m"
        f"{sing_note}"
    )
    fig.canvas.draw_idle()


def _switch_to_free():
    if state["mode"] != "Free":
        state["sync"] = True
        try:
            state["mode"] = "Free"
            radio.set_active(MODE_LABELS.index("Free"))
        finally:
            state["sync"] = False


def on_radio(label: str):
    if state["sync"]:
        return
    state["mode"] = label
    if label in PRESETS:
        q1_p, q2_p = PRESETS[label]
        state["sync"] = True
        try:
            s_q1.set_val(q1_p)
            s_q2.set_val(q2_p)
        finally:
            state["sync"] = False
    update_plot()


def on_joint_slider(_val):
    if state["sync"]:
        return
    _switch_to_free()
    update_plot()


def on_dq_slider(_val):
    update_plot()


def on_check(_label):
    update_plot()


def on_step_q1(_event):
    state["sync"] = True
    try:
        if state["mode"] != "Free":
            state["mode"] = "Free"
            radio.set_active(MODE_LABELS.index("Free"))
        s_q1.set_val(wrap_pi(s_q1.val + s_dq.val))
    finally:
        state["sync"] = False
    update_plot()


def on_step_q2(_event):
    state["sync"] = True
    try:
        if state["mode"] != "Free":
            state["mode"] = "Free"
            radio.set_active(MODE_LABELS.index("Free"))
        s_q2.set_val(wrap_pi(s_q2.val + s_dq.val))
    finally:
        state["sync"] = False
    update_plot()


radio.on_clicked(on_radio)
check_pred.on_clicked(on_check)
s_q1.on_changed(on_joint_slider)
s_q2.on_changed(on_joint_slider)
s_dq.on_changed(on_dq_slider)
btn_step1.on_clicked(on_step_q1)
btn_step2.on_clicked(on_step_q2)

update_plot()
plt.show()