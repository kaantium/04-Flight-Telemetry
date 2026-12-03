import math
from tkinter import ttk, font as tkFont
import matplotlib


#*************************************************************************************************************#
#*****************************************RENKLER VE YAZI TİPİ************************************************#
#*************************************************************************************************************#
PAGE        = "#f7f7f6"   # Kenar çubuğu zemini
SURFACE     = "#ffffff"   # Grafik / içerik zemini
BORDER      = "#e2e2df"   # İnce ayırıcı çizgiler
INK         = "#191919"   # Birincil yazı
INK_2       = "#666666"   # İkincil yazı (eksen, açıklama)
INK_3       = "#9a9a97"   # Yer tutucu yazı
GRID        = "#ececea"   # Grafik ızgarası
AXIS        = "#c2c2c2"   # Grafik eksen çizgisi
CURSOR      = "#a3a3a0"   # İmleç dikey çizgisi
SERIES      = "#257de0"   # Veri çizgisi
ACCENT      = "#1b64be"   # Birincil düğme
ACCENT_DARK = "#1757ac"   # Birincil düğme (üzerine gelince)
SELECT_BG   = "#e7f0fb"   # Seçili satır zemini
SELECT_LINE = "#bfd5f1"   # Seçili araç düğmesi çerçevesi
CRITICAL    = "#c4302f"   # Hata mesajı

FONT = "Segoe UI"


def scale(root):
    """Ekran ölçeği (100% = 1.0). Piksel cinsinden ölçüler bununla çarpılır."""
    return max(1.0, root.winfo_fpixels("1i") / 96.0)


def fmt_value(value):
    """Sayıları okunabilir, sabit hassasiyette yazar."""
    try:
        v = float(value)
    except (TypeError, ValueError):
        return "—"
    if not math.isfinite(v):
        return "—"
    a = abs(v)
    if a == 0:
        text = "0"
    elif a >= 1000:
        text = f"{v:.1f}"
    elif a >= 1:
        text = f"{v:.3f}"
    elif a >= 0.001:
        text = f"{v:.4f}"
    else:
        text = f"{v:.2e}"
    return text.replace("-", "−")


#*************************************************************************************************************#
#*****************************************TKINTER STİLLERİ****************************************************#
#*************************************************************************************************************#
def setup(root):
    s = scale(root)
    families = set(tkFont.families(root))
    family = FONT if FONT in families else tkFont.nametofont("TkDefaultFont").actual("family")

    for name in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont"):
        tkFont.nametofont(name).configure(family=family, size=9)

    root.configure(bg=PAGE)
    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure(".", background=PAGE, foreground=INK, font=(family, 9),
                    bordercolor=BORDER, lightcolor=PAGE, darkcolor=PAGE, focuscolor=PAGE)

    # Çerçeveler
    style.configure("Sidebar.TFrame", background=PAGE)
    style.configure("Main.TFrame", background=SURFACE)

    # Yazılar
    style.configure("TLabel", background=PAGE, foreground=INK)
    style.configure("Title.TLabel", font=(family, 11, "bold"))
    style.configure("Muted.TLabel", foreground=INK_2)
    style.configure("Section.TLabel", foreground=INK, font=(family, 9, "bold"))
    style.configure("Error.TLabel", foreground=CRITICAL)
    style.configure("Main.TLabel", background=SURFACE)
    style.configure("MainTitle.TLabel", background=SURFACE, font=(family, 11, "bold"))
    style.configure("MainMuted.TLabel", background=SURFACE, foreground=INK_2)
    style.configure("Value.TLabel", background=PAGE, foreground=INK, font=(family, 9))

    # Ayırıcı
    style.configure("TSeparator", background=BORDER)

    # Birincil düğme
    pad = (int(12 * s), int(6 * s))
    style.configure("Primary.TButton", background=ACCENT, foreground="#ffffff", borderwidth=0,
                    focusthickness=0, padding=pad, font=(family, 9, "bold"),
                    lightcolor=ACCENT, darkcolor=ACCENT, bordercolor=ACCENT)
    style.map("Primary.TButton",
              background=[("pressed", ACCENT_DARK), ("active", ACCENT_DARK)],
              lightcolor=[("pressed", ACCENT_DARK), ("active", ACCENT_DARK)],
              darkcolor=[("pressed", ACCENT_DARK), ("active", ACCENT_DARK)],
              bordercolor=[("pressed", ACCENT_DARK), ("active", ACCENT_DARK)])

    # Grafik araç düğmeleri
    tool_pad = (int(8 * s), int(3 * s))
    style.configure("Tool.TButton", background=SURFACE, foreground=INK, borderwidth=1,
                    bordercolor=BORDER, lightcolor=SURFACE, darkcolor=SURFACE,
                    focusthickness=0, padding=tool_pad)
    style.map("Tool.TButton",
              background=[("disabled", SURFACE), ("pressed", PAGE), ("active", PAGE)],
              lightcolor=[("pressed", PAGE), ("active", PAGE)],
              darkcolor=[("pressed", PAGE), ("active", PAGE)],
              foreground=[("disabled", INK_3)])
    style.configure("ToolOn.TButton", background=SELECT_BG, foreground=ACCENT, borderwidth=1,
                    bordercolor=SELECT_LINE, lightcolor=SELECT_BG, darkcolor=SELECT_BG,
                    focusthickness=0, padding=tool_pad)
    style.map("ToolOn.TButton",
              background=[("active", SELECT_BG)],
              lightcolor=[("active", SELECT_BG)],
              darkcolor=[("active", SELECT_BG)])

    # Metin bağlantısı gibi görünen düğme
    style.configure("Link.TButton", background=PAGE, foreground=ACCENT, borderwidth=0,
                    focusthickness=0, padding=0, lightcolor=PAGE, darkcolor=PAGE, bordercolor=PAGE)
    style.map("Link.TButton",
              foreground=[("disabled", INK_3), ("active", ACCENT_DARK)],
              background=[("active", PAGE)])

    # Arama kutusu
    style.configure("TEntry", fieldbackground=SURFACE, foreground=INK, bordercolor=BORDER,
                    lightcolor=SURFACE, darkcolor=SURFACE, insertcolor=INK,
                    padding=(int(6 * s), int(4 * s)))
    style.map("TEntry", bordercolor=[("focus", ACCENT)], lightcolor=[("focus", SURFACE)])
    style.configure("Placeholder.TEntry", foreground=INK_3)

    # Okları olmayan ince kaydırma çubuğu
    style.layout("Thin.Vertical.TScrollbar", [
        ("Vertical.Scrollbar.trough", {"sticky": "ns", "children": [
            ("Vertical.Scrollbar.thumb", {"expand": "1", "sticky": "nswe"})]})])
    style.configure("Thin.Vertical.TScrollbar", troughcolor=SURFACE, background="#d4d4d1",
                    bordercolor=SURFACE, lightcolor="#d4d4d1", darkcolor="#d4d4d1",
                    gripcount=0, arrowsize=int(8 * s), width=int(8 * s))
    style.map("Thin.Vertical.TScrollbar", background=[("active", "#bdbdba")])

    # İmleç değerleri tablosu
    style.configure("Readout.Treeview", background=PAGE, fieldbackground=PAGE, foreground=INK,
                    borderwidth=0, rowheight=int(22 * s), font=(family, 9))
    style.map("Readout.Treeview", background=[("selected", PAGE)], foreground=[("selected", INK)])
    style.layout("Readout.Treeview", [("Treeview.treearea", {"sticky": "nswe"})])

    return family


#*************************************************************************************************************#
#*****************************************MATPLOTLIB STİLİ****************************************************#
#*************************************************************************************************************#
def setup_matplotlib(family):
    matplotlib.rcParams.update({
        "font.family": [family, "DejaVu Sans"],
        "font.size": 8,
        "figure.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "axes.edgecolor": AXIS,
        "axes.linewidth": 0.8,
        "axes.labelcolor": INK_2,
        "axes.labelsize": 8,
        "axes.titlesize": 9,
        "axes.titlecolor": INK,
        "axes.titlelocation": "left",
        "axes.titlepad": 6,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.formatter.useoffset": False,
        "axes.unicode_minus": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "grid.linestyle": "-",
        "xtick.color": INK_2,
        "ytick.color": INK_2,
        "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "xtick.major.pad": 4,
        "ytick.major.pad": 4,
        "lines.solid_joinstyle": "round",
        "lines.solid_capstyle": "round",
    })
