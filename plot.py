import matplotlib.pyplot as plt
import numpy as np
import mplcursors

# ---------- dummy data (30 leads) ----------
np.random.seed(42)
n = 30
lead_ids = np.arange(1001, 1001 + n)
intent = np.random.choice([0, 1], n, p=[0.4, 0.6])
priority = np.round(0.2 + 0.6 * np.random.rand(n), 2)
kernel = np.round(0.3 + 0.4 * np.random.rand(n), 2)
rbf = np.round(0.3 + 0.4 * np.random.rand(n), 2)
gap = np.round(kernel - rbf, 2)
unc = np.round(np.random.rand(n) * 0.1, 2)
ent = np.round(np.random.rand(n) * 0.2, 2)
qfeat = np.random.randint(0, 15, n)

# Normalize axes (Priority, Kernel, RBF, Gap, Unc, Ent, QFeat)
axes = ['Priority', 'Kernel', 'RBF', 'Gap', 'Unc', 'Ent', 'QFeat']
raw = np.column_stack([priority, kernel, rbf, gap, unc, ent, qfeat])
norm = np.zeros_like(raw, dtype=float)
for i in range(raw.shape[1]):
    col = raw[:, i]
    if i == 6:  # QFeat
        norm[:, i] = col / 15.0
    else:
        minv, maxv = col.min(), col.max()
        norm[:, i] = (col - minv) / (maxv - minv) if maxv > minv else 0.5

# ---------- Plot ----------
fig, ax = plt.subplots(figsize=(12, 6))
lines = []
for i in range(n):
    cmap = plt.cm.Blues if intent[i] == 1 else plt.cm.Oranges
    c_intensity = 0.2 + 0.8 * (priority[i] - priority.min()) / (priority.max() - priority.min())
    line, = ax.plot(range(len(axes)), norm[i], marker='o', markersize=2,
                    linewidth=0.8, alpha=0.7, color=cmap(c_intensity))
    lines.append(line)

ax.set_xticks(range(len(axes)))
ax.set_xticklabels(axes)
ax.set_title('Parallel Coordinates – Hover for Lead ID (others stay blurred)')

# ---------- Persistent hover logic ----------
highlight_idx = [None]  # mutable

def set_highlight(idx):
    """Apply highlight to line idx, blur others."""
    for i, l in enumerate(lines):
        if i == idx:
            l.set_linewidth(2.0)
            l.set_alpha(1.0)
        else:
            l.set_linewidth(0.6)
            l.set_alpha(0.3)   # 50% blur
    fig.canvas.draw_idle()

def reset_all():
    """Restore all lines to default appearance."""
    for l in lines:
        l.set_linewidth(0.8)
        l.set_alpha(0.7)
    fig.canvas.draw_idle()

def on_hover(sel):
    global highlight_idx
    idx = lines.index(sel.artist)
    highlight_idx[0] = idx
    sel.annotation.set_text(f"Lead ID: {lead_ids[idx]}")
    sel.annotation.get_bbox_patch().set(fc="white", alpha=0.9)
    set_highlight(idx)

def on_leave(sel):
    """Do NOT reset; we keep the highlight until mouse leaves all lines."""
    pass

# Fallback: if mouse moves away from any line, reset after a short delay
def on_mouse_move(event):
    """Check if cursor is over any line; if not, reset."""
    if event.inaxes != ax:
        reset_all()
        return
    # Determine if we are over any line artist
    over_line = False
    for line in lines:
        if line.contains(event)[0]:
            over_line = True
            break
    if not over_line:
        reset_all()

cursor = mplcursors.cursor(lines, hover=True)
cursor.connect("add", on_hover)
cursor.connect("remove", on_leave)
fig.canvas.mpl_connect("motion_notify_event", on_mouse_move)

plt.tight_layout()
plt.show()
