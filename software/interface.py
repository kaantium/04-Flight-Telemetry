import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from data import EditedData, uploadCSV
from graphics import PlotChart, ChartControls, DetailWindow, fit_Canvas
import theme as T


RESOURCES_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "resources"))
MANY_CHARTS = 6  #Bu sayının üzerinde grafik seçilince performans notu gösterilir.


class BYG2:

#**********************************************************************************************************************************************************************************#
#******************************************************************************INITIATION (START)**********************************************************************************#
#**********************************************************************************************************************************************************************************#
    def __init__(self, root, edited: EditedData):
        try:
            self.root = root
            self.edited = edited                                    #Aerodinamik parametrelerin hesaplanması için planlandı.
            self.s = T.scale(root)                                  #Ekran ölçeği (yüksek DPI ekranlar için)
            family = T.setup(root)                                  #Tkinter stilleri
            T.setup_matplotlib(family)                              #Grafik stili

            self.data_raw = None
            self.all_Parameters = []                                #Listede gösterilebilecek tüm sütunlar (dosya sırasıyla)
            self.visible_Parameters = []                            #Arama filtresinden geçen sütunlar
            self.selected_Parameters = set()

            self.root.title("Uçuş Telemetri Verisi İnceleme (BYG2)")
            self.dataDescription = self.dataNaming()                #Log dosyasındaki parametre isimleri daha anlaşılır isimler ile değiştirildi.
            self.setWindows()
            self.createPanels()
            self.plotter.show_empty(self.figure, "Başlamak için bir log dosyası açın", "CSV biçimindeki uçuş telemetri kaydı")
        except Exception as e:
            messagebox.showerror("HATA", f"Uygulama başlatılırken hata: {str(e)}")

    def px(self, value):
        return int(value * self.s)

    def setWindows(self):
        window_width, window_height = self.px(1320), self.px(820)
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        window_width = min(window_width, screen_width - 40)
        window_height = min(window_height, screen_height - 80)
        xPos = (screen_width - window_width) // 2
        yPos = (screen_height - window_height) // 3
        self.root.geometry(f"{window_width}x{window_height}+{xPos}+{yPos}")
        self.root.minsize(self.px(900), self.px(560))

    def dataNaming(self):
        return {                                                    #Açıklamalar mail ile gelen tablodan alındı.
            "time_sn": "Zaman (s)",
            "ctrlong": "Boylamsal kontrol durumu",
            "ctrlatr": "Yatış kontrol durumu",
            "ax_m_s2": "X ivmesi (m/s²)",
            "ay_m_s2": "Y ivmesi (m/s²)",
            "az_m_s2": "Z ivmesi (m/s²)",
            "p_rad_s": "Yatış hızı p (rad/s)",
            "q_rad_s": "Dikilme hızı q (rad/s)",
            "r_rad_s": "Sapma hızı r (rad/s)",
            "quat_e0": "Quaternion e0 (w)",
            "quat_ex": "Quaternion ex",
            "quat_ey": "Quaternion ey",
            "quat_ez": "Quaternion ez",
            "alpha_rad": "Hücum açısı α (rad)",
            "beta_rad": "Kayış açısı β (rad)",
            "tas_m_s": "Gerçek hava hızı (m/s)",
            "de_rad": "Elevatör açısı (rad)",
            "dr_rad": "Dümen açısı (rad)",
            "da_rad": "Kanatçık açısı (rad)",
            "mass_kg": "Kütle (kg)",
            "thrust_N_1": "İtki (N)",
            "lat_rad": "Enlem (rad)",
            "lon_rad": "Boylam (rad)",
            "alt_m": "İrtifa (m)",
            "rho": "Hava yoğunluğu (kg/m³)",
            "CL": "Kaldırma katsayısı CL",
            "CD": "Sürükleme katsayısı CD",
            "Cm": "Moment katsayısı Cm",
            "roll_rad": "Roll açısı φ (rad)",
            "pitch_rad": "Pitch açısı θ (rad)",
            "yaw_rad": "Yaw açısı ψ (rad)",
            "north_m": "Kuzey konumu (m)",
            "east_m": "Doğu konumu (m)",
            "down_m": "Aşağı konumu (m)",
            "u": "Gövde hızı u (m/s)",
            "v": "Gövde hızı v (m/s)",
            "w": "Gövde hızı w (m/s)",
        }

    def label_Of(self, column):
        return self.dataDescription.get(column, column)
#**********************************************************************************************************************************************************************************#
#******************************************************************************INITIATION (STOP)***********************************************************************************#
#**********************************************************************************************************************************************************************************#





#**********************************************************************************************************************************************************************************#
#******************************************************************************CREATE PANELS (START)*******************************************************************************#
#**********************************************************************************************************************************************************************************#
    def createPanels(self):
        self.root.columnconfigure(0, weight=0)
        self.root.columnconfigure(1, weight=0)
        self.root.columnconfigure(2, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.sidebar = ttk.Frame(self.root, style="Sidebar.TFrame", width=self.px(300))
        self.sidebar.grid(row=0, column=0, sticky="ns")
        self.sidebar.grid_propagate(False)
        self.sidebar.columnconfigure(0, weight=1)

        ttk.Separator(self.root, orient="vertical").grid(row=0, column=1, sticky="ns")

        self.main = ttk.Frame(self.root, style="Main.TFrame")
        self.main.grid(row=0, column=2, sticky="nsew")

        self.createPanels_Header()
        self.createPanels_FileSelection()
        self.createPanels_ParameterSelection()
        self.createPanels_Explain()
        self.createPanels_Graphics()

    #--------------------------------------------KENAR ÇUBUĞU--------------------------------------------#
    def section(self, row, text, top=20):
        ttk.Label(self.sidebar, text=text, style="Section.TLabel").grid(
            row=row, column=0, sticky="w", padx=self.px(20), pady=(self.px(top), self.px(8)))

    def createPanels_Header(self):
        header = ttk.Frame(self.sidebar, style="Sidebar.TFrame")
        header.grid(row=0, column=0, sticky="ew", padx=self.px(20), pady=(self.px(20), 0))
        ttk.Label(header, text="Uçuş telemetrisi", style="Title.TLabel").pack(anchor="w")
        ttk.Label(header, text="Log inceleme ve aerodinamik hesaplar", style="Muted.TLabel").pack(anchor="w", pady=(self.px(2), 0))

    def createPanels_FileSelection(self):
        self.section(1, "Log dosyası", top=24)
        box = ttk.Frame(self.sidebar, style="Sidebar.TFrame")
        box.grid(row=2, column=0, sticky="ew", padx=self.px(20))
        self.btn_Load = ttk.Button(box, text="CSV dosyası aç…", style="Primary.TButton",
                                   takefocus=False, command=self.fileLoad)
        self.btn_Load.pack(anchor="w")
        self.lbl_FileName = ttk.Label(box, text="Dosya seçilmedi", style="Muted.TLabel")
        self.lbl_FileName.pack(anchor="w", pady=(self.px(10), 0))
        self.lbl_LoadingStatu = ttk.Label(box, text="", style="Muted.TLabel")
        self.lbl_LoadingStatu.pack(anchor="w", pady=(self.px(2), 0))

    def createPanels_ParameterSelection(self):
        head = ttk.Frame(self.sidebar, style="Sidebar.TFrame")
        head.grid(row=3, column=0, sticky="ew", padx=self.px(20), pady=(self.px(24), self.px(8)))
        ttk.Label(head, text="Parametreler", style="Section.TLabel").pack(side="left")
        self.btn_Clear = ttk.Button(head, text="Temizle", style="Link.TButton", takefocus=False,
                                    command=self.clearSelection)
        self.btn_Clear.pack(side="right")
        self.lbl_SelectedCount = ttk.Label(head, text="", style="Muted.TLabel")
        self.lbl_SelectedCount.pack(side="right", padx=(0, self.px(10)))

        self.searchVar = tk.StringVar()
        self.ent_Search = ttk.Entry(self.sidebar, textvariable=self.searchVar)
        self.ent_Search.grid(row=4, column=0, sticky="ew", padx=self.px(20))
        self.placeholder = "Ara"
        self.ent_Search.bind("<FocusIn>", self._search_FocusIn)
        self.ent_Search.bind("<FocusOut>", self._search_FocusOut)
        self._search_FocusOut()
        self.searchVar.trace_add("write", lambda *a: self.listUpdate())

        frame = tk.Frame(self.sidebar, bg=T.SURFACE, highlightthickness=1,
                         highlightbackground=T.BORDER, highlightcolor=T.BORDER)
        frame.grid(row=5, column=0, sticky="nsew", padx=self.px(20), pady=(self.px(8), 0))
        self.sidebar.rowconfigure(5, weight=3)
        self.lBox_ParameterSelection = tk.Listbox(
            frame, selectmode=tk.MULTIPLE, exportselection=False, activestyle="none",
            bd=0, highlightthickness=0, relief="flat", bg=T.SURFACE, fg=T.INK,
            selectbackground=T.SELECT_BG, selectforeground=T.ACCENT, font=(T.FONT, 9))
        scroll = ttk.Scrollbar(frame, orient="vertical", style="Thin.Vertical.TScrollbar",
                               command=self.lBox_ParameterSelection.yview)
        self.lBox_ParameterSelection.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y", pady=self.px(2))
        self.lBox_ParameterSelection.pack(side="left", fill="both", expand=True, padx=(self.px(6), 0), pady=self.px(4))
        self.lBox_ParameterSelection.bind("<<ListboxSelect>>", self.chart_ADDandDelete)
        self.updateSelectedCount()

    def _search_FocusIn(self, event=None):
        if self.ent_Search.cget("style") == "Placeholder.TEntry":
            self.ent_Search.configure(style="TEntry")
            self.searchVar.set("")

    def _search_FocusOut(self, event=None):
        if not self.searchVar.get():
            self.ent_Search.configure(style="Placeholder.TEntry")
            self.searchVar.set(self.placeholder)

    def searchText(self):
        if self.ent_Search.cget("style") == "Placeholder.TEntry":
            return ""
        return self.searchVar.get().strip().lower()

    def createPanels_Explain(self):
        head = ttk.Frame(self.sidebar, style="Sidebar.TFrame")
        head.grid(row=6, column=0, sticky="ew", padx=self.px(20), pady=(self.px(24), self.px(6)))
        ttk.Label(head, text="İmleç", style="Section.TLabel").pack(side="left")
        self.lbl_CursorTime = ttk.Label(head, text="", style="Muted.TLabel")
        self.lbl_CursorTime.pack(side="right")

        self.textExplain = ttk.Treeview(self.sidebar, columns=("value",), show="tree",
                                        style="Readout.Treeview", selectmode="none", height=6)
        self.textExplain.column("#0", anchor="w", stretch=True)
        self.textExplain.column("value", anchor="e", width=self.px(90), stretch=False)
        self.textExplain.grid(row=7, column=0, sticky="nsew", padx=self.px(14), pady=(0, self.px(16)))
        self.lbl_CursorHint = ttk.Label(self.sidebar, text="Grafik seçildiğinde, imlecin altındaki\ndeğerler burada görünür.", style="Muted.TLabel", justify="left")
        self.lbl_CursorHint.grid(row=7, column=0, sticky="nw", padx=self.px(20))
        self.sidebar.rowconfigure(7, weight=2)

    #--------------------------------------------GRAFİK ALANI--------------------------------------------#
    def createPanels_Graphics(self):
        self.main.columnconfigure(0, weight=1)
        self.main.rowconfigure(2, weight=1)

        header = ttk.Frame(self.main, style="Main.TFrame", padding=(self.px(20), self.px(16), self.px(20), self.px(14)))
        header.grid(row=0, column=0, sticky="ew")
        titles = ttk.Frame(header, style="Main.TFrame")
        titles.pack(side="left")
        ttk.Label(titles, text="Zaman serileri", style="MainTitle.TLabel").pack(anchor="w")
        self.lbl_ChartInfo = ttk.Label(titles, text="Dosya yüklenmedi", style="MainMuted.TLabel")
        self.lbl_ChartInfo.pack(anchor="w", pady=(self.px(2), 0))

        ttk.Separator(self.main).grid(row=1, column=0, sticky="ew")

        body = ttk.Frame(self.main, style="Main.TFrame")
        body.grid(row=2, column=0, sticky="nsew")
        self.figure = Figure(dpi=100, layout="constrained")
        self.figure.get_layout_engine().set(w_pad=0.12, h_pad=0.1, hspace=0.06, wspace=0.06)
        self.canvas = FigureCanvasTkAgg(self.figure, master=body)
        self.canvas.get_tk_widget().configure(highlightthickness=0, bg=T.SURFACE)
        self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=self.px(8), pady=self.px(8))
        fit_Canvas(self.canvas)

        self.controls = ChartControls(header, self.canvas)
        self.controls.pack(side="right")
        self.plotter = PlotChart(self.updateInfo, self.controls.is_navigating, self.openDetail)
#**********************************************************************************************************************************************************************************#
#******************************************************************************CREATE PANELS (END)*********************************************************************************#
#**********************************************************************************************************************************************************************************#





#**********************************************************************************************************************************************************************************#
#******************************************************************************USING APP (START)***********************************************************************************#
#**********************************************************************************************************************************************************************************#
    def fileLoad(self):
        try:
            initial = RESOURCES_DIR if os.path.isdir(RESOURCES_DIR) else None
            file_path = filedialog.askopenfilename(
                title="Log dosyası seç", initialdir=initial,
                filetypes=[("CSV dosyaları", "*.csv"), ("Tüm dosyalar", "*.*")])
            if not file_path:
                return                                                                  #Kullanıcı vazgeçti; mevcut durum korunur.
            data = self.fileProcess(file_path)
            if data is None:
                self.lbl_LoadingStatu.configure(text="Dosya yüklenemedi", style="Error.TLabel")
                return

            self.data_raw = data
            self.all_Parameters = [col for col in data.columns if col != "time_sn"]
            self.selected_Parameters = set()
            self.fileName = os.path.basename(file_path)
            self.lbl_FileName.configure(text=self.fileName, style="TLabel")
            self.lbl_LoadingStatu.configure(text=self.fileSummary(data), style="Muted.TLabel")
            self.listUpdate()
            self.chart_Redraw()
        except Exception as e:
            messagebox.showerror("HATA", f"Dosya yüklenirken hata: {str(e)}")
            self.lbl_LoadingStatu.configure(text="Dosya yüklenemedi", style="Error.TLabel")

    def fileSummary(self, data):
        rows = str(len(data))
        if "time_sn" in data.columns and len(data) > 1:
            t = data["time_sn"]
            duration = f"{t.iloc[-1] - t.iloc[0]:.1f}"
            step = t.diff().median()
            rate = f" · {1 / step:.0f} Hz" if step and step > 0 else ""
            return f"{rows} kayıt · {duration} s{rate}"
        return f"{rows} kayıt"

    def fileProcess(self, file_path):
        try:
            data_raw = uploadCSV(file_path)                                             #data.py dosyası içerisinden metoda erişim yapıldı.
            if data_raw is None:
                return None
            if "time_sn" not in data_raw.columns:
                messagebox.showerror("HATA", "Dosyada 'time_sn' (zaman) sütunu bulunamadı.")
                return None
            return self.edited.process(data_raw)
        except Exception as e:
            messagebox.showerror("HATA", f"Dosya işlenirken hata: {str(e)}")
            return None

    def listUpdate(self):
        try:
            query = self.searchText()
            self.visible_Parameters = [p for p in self.all_Parameters
                                       if not query or query in self.label_Of(p).lower() or query in p.lower()]
            self.lBox_ParameterSelection.delete(0, tk.END)
            for i, p in enumerate(self.visible_Parameters):
                self.lBox_ParameterSelection.insert(tk.END, "  " + self.label_Of(p))
                if p in self.selected_Parameters:
                    self.lBox_ParameterSelection.selection_set(i)
        except Exception as e:
            messagebox.showerror("HATA", f"Liste güncellenirken hata: {str(e)}")

    def chart_ADDandDelete(self, event=None):
        selected_now = set(self.lBox_ParameterSelection.curselection())
        for i, p in enumerate(self.visible_Parameters):                                 #Filtre dışında kalan seçimler korunur.
            if i in selected_now:
                self.selected_Parameters.add(p)
            else:
                self.selected_Parameters.discard(p)
        self.chart_Redraw()

    def clearSelection(self):
        self.selected_Parameters = set()
        self.lBox_ParameterSelection.selection_clear(0, tk.END)
        self.chart_Redraw()

    def updateSelectedCount(self):
        n = len(self.selected_Parameters)
        self.lbl_SelectedCount.configure(text=f"{n} seçili" if n else "")
        self.btn_Clear.state(["!disabled"] if n else ["disabled"])

    def chart_Redraw(self):
        try:
            self.updateSelectedCount()
            selected = [p for p in self.all_Parameters if p in self.selected_Parameters]   #Dosyadaki sıra korunur.
            self.textExplain.delete(*self.textExplain.get_children())
            self.lbl_CursorTime.configure(text="")

            if self.data_raw is None:
                return
            if not selected:
                self.lbl_CursorHint.grid()
                self.controls.set_enabled(False)
                self.lbl_ChartInfo.configure(text=self.fileName)
                self.plotter.show_empty(self.figure, "Soldaki listeden parametre seçin",
                                        "Birden fazla seçim yapılabilir · ayrıntı için grafiğe çift tıklayın")
                return

            self.lbl_CursorHint.grid_remove()
            for p in selected:
                self.textExplain.insert("", tk.END, iid=p, text=self.label_Of(p), values=("—",))

            info = f"{self.fileName} · {len(selected)} grafik"
            if len(selected) > MANY_CHARTS:
                info += " · çok sayıda grafik etkileşimi yavaşlatabilir"
            self.lbl_ChartInfo.configure(text=info)

            self.controls.set_enabled(True)
            self.plotter.plot(self.figure, self.data_raw, "time_sn", selected, [self.label_Of(p) for p in selected])
            self.controls.reset()
        except Exception as e:
            messagebox.showerror("HATA", f"Grafik çizilirken hata: {str(e)}")

    def updateInfo(self, t, values):
        if t is None:
            self.lbl_CursorTime.configure(text="")
            for item in self.textExplain.get_children():
                self.textExplain.set(item, "value", "—")
            return
        self.lbl_CursorTime.configure(text=f"t = {t:.2f} s")
        for p, value in values:
            if self.textExplain.exists(p):
                self.textExplain.set(p, "value", T.fmt_value(value))

    def openDetail(self, parameter, title):
        try:
            DetailWindow(self.root, self.data_raw, "time_sn", parameter, title)
        except Exception as e:
            messagebox.showerror("HATA", f"Grafik detay penceresi oluşturulurken hata: {str(e)}")
#**********************************************************************************************************************************************************************************#
#******************************************************************************USING APP (END)*************************************************************************************#
#**********************************************************************************************************************************************************************************#
