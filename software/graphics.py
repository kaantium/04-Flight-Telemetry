import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import theme as T


#*************************************************************************************************************#
#***********************************GRAFİK ÇİZDİRME SINIFLARI (START)*****************************************#
#*************************************************************************************************************#
class IChart: #SOLID prensiblerine uygunluk, bağımlılığın azaltılması ve geliştilebilirlik için arayüz sınıfı kullanılmıştır.
    def plot(self, figure, data_raw, x_column, parameters, y_labels):
        raise NotImplementedError


class PlotChart(IChart):
    '''
    Seçilen her parametreyi ortak zaman eksenli ayrı bir grafikte çizer.
    İmleç (dikey çizgi + nokta) blitting ile çizilir: fare hareketinde yalnızca imleç güncellenir,
    tüm figür yeniden çizilmez.
        on_cursor(t, [(parametre, değer), ...])  -> imleç hareket ettiğinde; ayrılınca on_cursor(None, None)
        is_navigating()                          -> kaydırma / yakınlaştırma modu açık mı
        on_open_detail(parametre, başlık)        -> grafiğe çift tıklanınca (None ise kapalı)
    '''
    def __init__(self, on_cursor, is_navigating=lambda: False, on_open_detail=None):
        self.on_cursor = on_cursor
        self.is_navigating = is_navigating
        self.on_open_detail = on_open_detail
        self.figure = None
        self.axes = []
        self.cursors = []
        self._cids = []
        self._background = None

    #------------------------------------------------------------------------------------------#
    def show_empty(self, figure, line1, line2=""):
        self._reset(figure)
        figure.text(0.5, 0.515, line1, ha="center", va="center", color=T.INK, fontsize=10)
        if line2:
            figure.text(0.5, 0.48, line2, ha="center", va="center", color=T.INK_2, fontsize=8.5)
        figure.canvas.draw_idle()

    def plot(self, figure, data_raw, x_column, parameters, y_labels):
        try:
            self._reset(figure)
            self.x = data_raw[x_column].to_numpy(dtype=float)
            self.parameters = list(parameters)
            self.y = {p: data_raw[p].to_numpy(dtype=float) for p in parameters}

            n = len(parameters)
            cols = 1 if n <= 3 else (2 if n <= 8 else 3)
            rows = int(np.ceil(n / cols))
            grid = figure.subplots(rows, cols, sharex=True, squeeze=False)

            for i, axis in enumerate(grid.flat):
                if i >= n:
                    axis.set_visible(False)
                    continue
                p, title = parameters[i], y_labels[i]
                y = self.y[p]

                axis.plot(self.x, y, color=T.SERIES, linewidth=1.4)
                axis.set_title(title, loc="left")
                if cols <= 2:
                    axis.set_title(stats_Text(y), loc="right", color=T.INK_2, fontsize=7.5)
                axis.margins(x=0, y=0.1)

                below = i + cols
                is_bottom = below >= n
                axis.tick_params(labelbottom=is_bottom)
                if is_bottom:
                    axis.set_xlabel("Zaman (s)")

                vline = axis.axvline(self.x[0], color=T.CURSOR, linewidth=0.8, animated=True, visible=False)
                (dot,) = axis.plot([], [], "o", markersize=6, markerfacecolor=T.SERIES,
                                   markeredgecolor=T.SURFACE, markeredgewidth=1.5,
                                   animated=True, visible=False, zorder=5)
                self.axes.append(axis)
                self.cursors.append((vline, dot, p))

            canvas = figure.canvas
            self._cids = [
                canvas.mpl_connect("draw_event", self._on_draw),
                canvas.mpl_connect("motion_notify_event", self._on_move),
                canvas.mpl_connect("figure_leave_event", lambda e: self._hide()),
                canvas.mpl_connect("button_press_event", self._on_click),
            ]
            canvas.draw_idle()
        except Exception as e:
            messagebox.showerror("Hata", f"Grafikler oluşturulurken hata: {str(e)}")

    #------------------------------------------------------------------------------------------#
    def _reset(self, figure):
        if self.figure is not None:
            for cid in self._cids:
                self.figure.canvas.mpl_disconnect(cid)
        self._cids = []
        self._background = None
        self.axes = []
        self.cursors = []
        self.figure = figure
        figure.clear()

    def _on_draw(self, event):
        self._background = self.figure.canvas.copy_from_bbox(self.figure.bbox)
        if any(v.get_visible() for v, _, _ in self.cursors):
            self._blit()

    def _blit(self):
        canvas = self.figure.canvas
        if self._background is None:
            return
        canvas.restore_region(self._background)
        for vline, dot, _ in self.cursors:
            if vline.get_visible():
                self.figure.draw_artist(vline)
                self.figure.draw_artist(dot)
        canvas.blit(self.figure.bbox)

    def _hide(self):
        if not self.cursors or not self.cursors[0][0].get_visible():
            return
        for vline, dot, _ in self.cursors:
            vline.set_visible(False)
            dot.set_visible(False)
        self._blit()
        self.on_cursor(None, None)

    def _on_move(self, event):
        try:
            if event.inaxes not in self.axes or event.xdata is None:
                self._hide()
                return
            index = int(np.argmin(np.abs(self.x - event.xdata)))  #En yakın zaman değeri
            t = self.x[index]
            values = []
            for vline, dot, p in self.cursors:
                value = self.y[p][index]
                vline.set_xdata([t, t])
                dot.set_data([t], [value])
                vline.set_visible(True)
                dot.set_visible(True)
                values.append((p, value))
            self._blit()
            self.on_cursor(t, values)
        except Exception as e:
            messagebox.showerror("Hata", f"Mouse hareketi sırasında hata: {str(e)}")

    def _on_click(self, event):
        if self.on_open_detail is None or event.button != 1 or not event.dblclick:
            return
        if event.inaxes not in self.axes or self.is_navigating():
            return
        i = self.axes.index(event.inaxes)
        self.on_open_detail(self.cursors[i][2], event.inaxes.get_title(loc="left"))


class GraphicManagement(NavigationToolbar2Tk):
    '''Matplotlib araç çubuğu; görünmez tutulur, işlevleri ChartControls düğmelerinden çağrılır.'''
    def __init__(self, canvas, window):
        super().__init__(canvas, window, pack_toolbar=False)


class ChartControls(ttk.Frame):
    '''Kaydır / Yakınlaştır / Sıfırla / Kaydet düğmeleri.'''
    def __init__(self, parent, canvas, background_style="Main.TFrame"):
        super().__init__(parent, style=background_style)
        hidden = tk.Frame(parent)
        self.toolbar = GraphicManagement(canvas, hidden)

        self.btn_Pan = ttk.Button(self, text="Kaydır", style="Tool.TButton", takefocus=False,
                                  command=lambda: self._toggle(self.toolbar.pan))
        self.btn_Zoom = ttk.Button(self, text="Yakınlaştır", style="Tool.TButton", takefocus=False,
                                   command=lambda: self._toggle(self.toolbar.zoom))
        self.btn_Home = ttk.Button(self, text="Sıfırla", style="Tool.TButton", takefocus=False,
                                   command=self.toolbar.home)
        self.btn_Save = ttk.Button(self, text="Kaydet…", style="Tool.TButton", takefocus=False,
                                   command=self.toolbar.save_figure)
        for i, button in enumerate((self.btn_Pan, self.btn_Zoom, self.btn_Home, self.btn_Save)):
            button.grid(row=0, column=i, padx=(0 if i == 0 else 6, 0))
        self.set_enabled(False)

    def _toggle(self, action):
        action()
        self._refresh()

    def _refresh(self):
        mode = str(self.toolbar.mode)
        self.btn_Pan.configure(style="ToolOn.TButton" if mode == "pan/zoom" else "Tool.TButton")
        self.btn_Zoom.configure(style="ToolOn.TButton" if mode == "zoom rect" else "Tool.TButton")

    def is_navigating(self):
        return str(self.toolbar.mode) != ""

    def reset(self):
        self.toolbar.update()  #Yeni grafikler için yakınlaştırma geçmişi temizlendi.

    def set_enabled(self, enabled):
        if not enabled and self.is_navigating():
            (self.toolbar.pan if str(self.toolbar.mode) == "pan/zoom" else self.toolbar.zoom)()
            self._refresh()
        state = ["!disabled"] if enabled else ["disabled"]
        for button in (self.btn_Pan, self.btn_Zoom, self.btn_Home, self.btn_Save):
            button.state(state)


class DetailWindow:
    '''Tek bir parametrenin büyük grafiği; çift tıklamayla açılır.'''
    def __init__(self, master, data_raw, x_column, parameter, title):
        s = T.scale(master)
        self.window = tk.Toplevel(master, bg=T.SURFACE)
        self.window.title(title)
        self.window.geometry(f"{int(900 * s)}x{int(560 * s)}")
        self.window.minsize(int(520 * s), int(360 * s))

        header = ttk.Frame(self.window, style="Main.TFrame", padding=(int(16 * s), int(12 * s)))
        header.pack(fill="x")
        ttk.Label(header, text=title, style="MainTitle.TLabel").pack(side="left")

        values = data_raw[parameter].to_numpy(dtype=float)
        ttk.Label(header, text=stats_Text(values), style="MainMuted.TLabel").pack(side="left", padx=(int(12 * s), 0))

        ttk.Separator(self.window).pack(fill="x")

        footer = ttk.Frame(self.window, style="Main.TFrame", padding=(int(16 * s), int(8 * s), int(16 * s), int(12 * s)))
        footer.pack(side="bottom", fill="x")                         #Önce yerleştirildi; grafik kalan alanı kullanır.

        body = ttk.Frame(self.window, style="Main.TFrame")
        body.pack(fill="both", expand=True)
        self.figure = Figure(dpi=100, layout="constrained")
        self.figure.get_layout_engine().set(w_pad=0.12, h_pad=0.1)
        canvas = FigureCanvasTkAgg(self.figure, master=body)
        canvas.get_tk_widget().configure(highlightthickness=0, bg=T.SURFACE)
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=int(8 * s), pady=int(8 * s))
        fit_Canvas(canvas)
        self.controls = ChartControls(footer, canvas)
        self.controls.pack(side="left")
        self.controls.set_enabled(True)
        self.lbl_Cursor = ttk.Label(footer, text="", style="MainMuted.TLabel")
        self.lbl_Cursor.pack(side="right")

        self.plotter = PlotChart(self.update_Cursor, self.controls.is_navigating)
        self.plotter.plot(self.figure, data_raw, x_column, [parameter], [title])
        self.figure.axes[0].set_title("", loc="left")   #Başlık ve istatistikler zaten pencerenin üst kısmında yazıyor.
        self.figure.axes[0].set_title("", loc="right")

    def update_Cursor(self, t, values):
        if t is None:
            self.lbl_Cursor.configure(text="")
        else:
            self.lbl_Cursor.configure(text=f"t = {t:.2f} s     {T.fmt_value(values[0][1])}")
#*************************************************************************************************************#
#***********************************GRAFİK ÇİZDİRME SINIFLARI (END)*******************************************#
#*************************************************************************************************************#


def fit_Canvas(canvas):
    '''
    Matplotlib, yüksek DPI ekranlarda ölçek oranını pencere yerleştikten sonra uyguluyor; bu yüzden figür
    tuvalden büyük kalabiliyor. Pencere açıldıktan sonra figür boyutu tuvalin gerçek boyutuna eşitlenir.
    '''
    widget = canvas.get_tk_widget()
    widget.configure(width=1, height=1)  #Tuval pencereden yer istemesin; kalan alanı doldursun.

    def refit():
        ratio = round(T.scale(widget), 2)
        if hasattr(canvas, "_set_device_pixel_ratio") and canvas.device_pixel_ratio != ratio:
            canvas._set_device_pixel_ratio(ratio)  #Grafik yazıları arayüz yazılarıyla aynı ölçekte olsun.
        w, h = widget.winfo_width(), widget.winfo_height()
        if w > 1 and h > 1:
            widget.event_generate("<Configure>", width=w, height=h)

    def on_map(event):
        widget.after(150, refit)
        widget.unbind("<Map>")
    widget.bind("<Map>", on_map)


def stats_Text(values):
    return f"min {T.fmt_value(np.nanmin(values))}    ort {T.fmt_value(np.nanmean(values))}    maks {T.fmt_value(np.nanmax(values))}"
