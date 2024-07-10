import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox, font as tkFont
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from data import EditedData, uploadCSV
from graphics import IChart, PlotChart, GraphicManagement


class BYG2:


   
#**********************************************************************************************************************************************************************************#
#******************************************************************************INITIATION (START)**********************************************************************************#
#**********************************************************************************************************************************************************************************#
    def __init__(basement, root, edited: EditedData):
        try:
            basement.root = root                                                                             #Pencere oluşturuldu.
            basement.edited = edited                                                                         #Aerodinamik parametrelerin hesaplanması için planlandı.
            basement.stringVar = tk.StringVar()                                                              #Tkinter içerisindeki araçlar ile iletişim kurulması için stringVar tanımlandı.
            basement.plotter = PlotChart(basement.updateInfo)                                                #Grafiklerin çizimi updateInfo metoduyla tetiklenir.
            basement.root.title("Uçuş Telemetri Verisi İnceleme Projesi (BYG2)")
            basement.setWindows()                                                                            #Pencere yapılandırılmaları yapıldı.
            basement.dataDescription = basement.dataNaming()                                                 #Log dosyasındaki parametre isimleri daha anlaşılır isimler ile değiştirildi.
            basement.createPanels()                                                                          #Ekranda paneller ve içlerindeki diğer araçlar tanımlandı.
            basement.root.bind("<Configure>", basement.resizePanels)    
            basement.warning_shown = False  # Uyarının gösterilip gösterilmediğini takip eden değişken                                     #"<Configure>" pencere boyutlanınca devreye giriyor ve resizePanels metodu çalışır


        except Exception as e:
            messagebox.showerror("HATA", f"Uygulama başlatılırken hata: {str(e)}")

    def setWindows(basement):
        window_width = 1300
        window_height = 800
        screen_width = basement.root.winfo_screenwidth()
        screen_height = basement.root.winfo_screenheight()                                                      #Ekranın boyutları piksel cinsinde kaydedildi.
        xPos = (screen_width // 2) - (window_width // 2)
        yPos = (screen_height // 2) - (window_height // 2)
        basement.root.geometry(f"{window_width}x{window_height}+{xPos}+{yPos}")                                 #Pencerenin boyutu ayarlandı.

    def dataNaming(basement):
        return {                                                                                                #Açıklamalar mail ile gelen tablodan alındı.
            "time_sn": "Kayıt Zamanı",
            "ctrlong": "Boylamsal Kontrol Durumu",
            "ctrlatr": "Yatış Kontrol Durumu",
            "ax_m_s2": "X Yönünde İvme [m*(s^2)]",
            "ay_m_s2": "Y Yönünde İvme [m*(s^2)]",
            "az_m_s2": "Z Yönünde İvme [m*(s^2)]",
            "p_rad_s": "Yatış Hızı [rad*s]",
            "q_rad_s": "Dikilme Hızı [rad*s]",
            "r_rad_s": "Sapma Hızı [rad*s]",
            "quat_e0": "Duruş Açısı Quaterniyonu W Komponenti",
            "quat_ex": "Duruş Açısı Quaterniyonu X Komponenti",
            "quat_ey": "Duruş Açısı Quaterniyonu Y Komponenti",
            "quat_ez": "Duruş Açısı Quaterniyonu Z Komponenti",
            "alpha_rad": "Hava Aracı Hücum Açısı [rad]",
            "beta_rad": "Hava Aracı Kayış Açısı [rad]",
            "tas_m_s": "Hava Aracı Gerçek Hava Hızı [m*s]",
            "de_rad": "Hava Aracı Elevator Açılması [rad]",
            "dr_rad": "Hava Aracı Dümen Açısı [rad]",
            "da_rad": "Hava Aracı Kanatçık Açısı [rad]",
            "mass_kg": "Hava Aracı Kütlesi [kg]",
            "thrust_N_1": "Hava Aracı İtkisi [N]",
            "lat_rad": "Enlem [rad]",
            "lon_rad": "Boylam [rad]",
            "alt_m": "İrtifa [m]",
            "rho" : "Hava Yoğunluğu [kg/(m^3)]",
            "CL": "Kaldırma Katsayısı",
            "CD": "Sürükleme Katsayısı",
            "Cm": "Moment Katsayısı",
            "roll_rad": "Roll Açısı [rad]",
            "pitch_rad": "Pitch Açısı [rad]",
            "yaw_rad": "Yaw Açısı [rad]",
            "north_m": "Kuzey Koordinatı [m]",
            "east_m": "Doğu Koordinatı [m]",
            "down_m": "Aşağı Koordinatı [m]",
            "u": "X Yönünde Hız Komponenti",
            "v": "Y Yönünde Hız Komponenti",
            "w": "Z Yönünde Hız Komponenti"
        }
    
#**********************************************************************************************************************************************************************************#
#******************************************************************************INITIATION (STOP)***********************************************************************************#
#**********************************************************************************************************************************************************************************#





#**********************************************************************************************************************************************************************************#
#******************************************************************************CREATE PANELS (START)*******************************************************************************#
#**********************************************************************************************************************************************************************************#

    def createPanels(basement):
        try:                                                    #Araçların oluşturulması ayarlandı.
            basement.createPanels_FileSelection()
            basement.createPanels_ParameterSelection()
            basement.createPanels_Explain() 
            basement.createPanels_Graphics()
            basement.createPanels_Graphics_Toolbar()
        except Exception as e:
            messagebox.showerror("HATA", f"Araçlar oluşturulurken hata: {str(e)}")

    def createPanels_FileSelection(basement):
        #----------------------------------------------#
        basement.gBox_FileSelection = tk.LabelFrame(basement.root, text="Log Dosyası Seç")
        basement.gBox_FileSelection.place(relx=0.01, rely=0.01, relwidth=0.23, relheight=0.1)                                           #Yerleşim '0' ile '1' arasında yer alan değişkenler ile belirlendi. Sırasıyla x eksenindeki koordinat, y eksenindeki koordinat, genişlik ve uzunluk.
        #----------------------------------------------#
        basement.btn_Load = tk.Button(basement.gBox_FileSelection, text="Log Dosyasını İçeri Aktar", command=basement.fileLoad)
        basement.btn_Load.pack(pady=2)                                                                                                  # pady=2 : 2 piksel boşluk bırak
        #----------------------------------------------#
        basement.lbl_FileName = tk.Label(basement.gBox_FileSelection, text="")
        basement.lbl_FileName.pack()
        #----------------------------------------------#
        basement.lbl_LoadingStatu = tk.Label(basement.gBox_FileSelection, text="")
        basement.lbl_LoadingStatu.pack()
        #----------------------------------------------#
        basement.resize_gBox_FileSelection()                                                                                             #Ekran boyutuna göre uyumsuzluk yaşandığı için bu metot geliştirildi.

    def resize_gBox_FileSelection(basement):
        basement.gBox_FileSelection.update_idletasks()                                      #İşlemlerden önce tüm görevler tamamlandı.

        height_gBox_FileSelection = basement.gBox_FileSelection.winfo_height()

        fontSize_btn_Load = int(height_gBox_FileSelection * 0.15)                           #Butonun yazı boyutu groupbox'a göre oranlandı.
        fontSize_lbl_LoadingStatu = int(height_gBox_FileSelection * 0.1)                    #Yüklenme durumunu gösteren labelin yazı boyutu groupbox'a göre oranlandı.
        font_btn_Load = tkFont.Font(size=fontSize_btn_Load)                                 #Araç belirlenen değere göre oluşturuldu.
        font_lbl_FileName = tkFont.Font(size=fontSize_lbl_LoadingStatu)                     #Araç belirlenen değere göre oluşturuldu.

        basement.btn_Load.config(font=font_btn_Load)
        basement.lbl_FileName.config(font=font_lbl_FileName)
        basement.lbl_LoadingStatu.config(font=font_lbl_FileName)                            #Ekranda güncellenmeler yapıldı.

    def createPanels_Graphics(basement):
        basement.gBox_Graphics = tk.LabelFrame(basement.root, text="Grafik")
        basement.gBox_Graphics.place(relx=0.25, rely=0.01, relwidth=0.74, relheight=0.98)
        basement.figure = Figure(figsize=(5, 4), dpi=100)                                           #Grafiklerin çizildiği alan ayarlandı.
        basement.canvas = FigureCanvasTkAgg(basement.figure, master=basement.gBox_Graphics)         #Kanvas Figüre yerleştirildi.
        basement.canvas.get_tk_widget().pack(fill="both", expand=True)                              #Groupbox'ın içine dolduruldu.

    def createPanels_ParameterSelection(basement):
        basement.gBox_ParameterSelection = tk.LabelFrame(basement.root, text="Parametre Seçimi")
        basement.gBox_ParameterSelection.place(relx=0.01, rely=0.12, relwidth=0.23, relheight=0.35)
        basement.lbl_ParameterSelection = tk.Label(basement.gBox_ParameterSelection, text="Parametre Seçin:")
        basement.lbl_ParameterSelection.pack()
        basement.lBox_ParameterSelection = tk.Listbox(basement.gBox_ParameterSelection, selectmode=tk.MULTIPLE)
        basement.lBox_ParameterSelection.pack(fill="both", expand=True)
        basement.lBox_ParameterSelection.bind("<<ListboxSelect>>", basement.chart_ADDandDelete)

    def createPanels_Explain(basement):
        basement.gBox_Explain = tk.LabelFrame(basement.root, text="Grafik Yorumlama")
        basement.gBox_Explain.place(relx=0.01, rely=0.48, relwidth=0.23, relheight=0.43)
        basement.rtBox_Explain = tk.Frame(basement.gBox_Explain)
        basement.rtBox_Explain.pack(fill="both", expand=True)
        basement.scrollbar = tk.Scrollbar(basement.rtBox_Explain)
        basement.scrollbar.pack(side="right", fill="y")
        basement.textExplain = tk.Text(basement.rtBox_Explain, yscrollcommand=basement.scrollbar.set)
        basement.textExplain.pack(side="left", fill="both", expand=True)
        basement.scrollbar.config(command=basement.textExplain.yview)

    def createPanels_Graphics_Toolbar(basement):
        basement.gBox_GraphController = tk.LabelFrame(basement.root, text="Grafik Kontrolleri")
        basement.gBox_GraphController.place(relx=0.01, rely=0.92, relwidth=0.23, relheight=0.07)
        basement.toolbar = GraphicManagement(basement.canvas, basement.gBox_GraphController)
        basement.toolbar.update()



    def resizePanels(basement, event):
            try:
                basement.canvas.get_tk_widget().place_configure(relwidth=1, relheight=1)
                basement.resize_gBox_FileSelection()
            except Exception as e:
                messagebox.showerror("HATA", f"Pencere boyutlandırılırken hata: {str(e)}")

#**********************************************************************************************************************************************************************************#
#******************************************************************************CREATE PANELS (END)*********************************************************************************#
#**********************************************************************************************************************************************************************************#










#**********************************************************************************************************************************************************************************#
#******************************************************************************USING APP (START)***********************************************************************************#
#**********************************************************************************************************************************************************************************#
    def fileLoad(basement):
        try:
            file_path = filedialog.askopenfilename()
            if file_path:
                basement.data_raw = basement.fileProcess(file_path)
                if basement.data_raw is not None:
                    basement.listUpdate()
                    basement.lbl_FileName.config(text=file_path.split("/")[-1])                 #("/") ifadesiyle dosya yolu bu seperatörle bölünür listeye yazılır.[-1] ifadesiyle listenin son elemanı seçilir.
                    basement.lbl_LoadingStatu.config(text="Dosya başarıyla yüklendi.")
                else:
                    basement.lbl_LoadingStatu.config(text="Dosya yüklenemedi.")
            else:
                basement.lbl_LoadingStatu.config(text="Dosya yüklenemedi.")
        except Exception as e:
            messagebox.showerror("HATA", f"Dosya yüklenirken hata: {str(e)}")
            basement.lbl_LoadingStatu.config(text="Dosya yüklenemedi.")

    def fileProcess(basement, file_path):
        try:
            data_raw = uploadCSV(file_path)                                                     #data.py dosyası içerisinden metoda erişim yapıldı.
            if data_raw is not None:
                return basement.edited.process(data_raw)
            else:
                return None
        except Exception as e:
            messagebox.showerror("HATA", f"Dosya işlenirken hata: {str(e)}")
            return None

    def listUpdate(basement):
        try:
            basement.lBox_ParameterSelection.delete(0, tk.END)                                                                      #Listbox temizlendi.
            listbox_values = [basement.dataDescription.get(col, col) for col in basement.data_raw.columns if col != 'time_sn']      #Başlıklandırma yapıldı.
            for value in listbox_values:                                                                                            #Listbox'a ilave etme
                basement.lBox_ParameterSelection.insert(tk.END, value)
        except Exception as e:
            messagebox.showerror("HATA", f"Listbox güncellenirken hata: {str(e)}")

    def chart_ADDandDelete(basement, event):
        try:
            selectedIndice = basement.lBox_ParameterSelection.curselection()
            if not selectedIndice:  # Eğer herhangi bir parametre seçilmemişse
                basement.figure.clear()  # Grafik ekranını temizle
                basement.canvas.draw()  # Temizlenmiş ekranı göster
                basement.textExplain.delete("1.0", tk.END)  # Grafik yorumlama metin kutusunu temizle
                return
            
            if len(selectedIndice) > 6 and not basement.warning_shown:
                messagebox.showwarning(
                    "Uyarı",
                    "BU BİR HATA DEĞİLDİR!\n\nEğer bilgisayar donanımınız yeterli değilse, daha fazla parametre seçmeniz durumunda gösterilen grafik sayısı uygulamanın yavaşlamasına neden olabilir.\n\nUygulama geliştirilirken parametre seçim kısıtlaması düşünülmüştür. Ancak proje gereksinimlerinde herhangi bir kısıtlama istenmediği için yalnızca bu uyarının eklenmesi uygun görülmüştür.\n\nBu uyarı ekranı kullanıcının sürekli aynı uyarıyı almaması için yalnız bir kere görüntülenmesi sağlanmıştır."
                )
                basement.warning_shown = True  # Uyarı gösterildi olarak işaretle

            selectedDescription = [basement.lBox_ParameterSelection.get(i) for i in selectedIndice]
            selectedParameter = [basement.variableNaming(desc) for desc in selectedDescription]
            
            if selectedParameter:
                basement.plotter.plot(basement.figure, basement.data_raw, 'time_sn', selectedParameter, selectedDescription)
                basement.canvas.draw()                                                                                              #Grafiği çiz
        except Exception as e:
            messagebox.showerror("HATA", f"Grafik çizilirken hata: {str(e)}")

    def variableNaming(basement, description):
        try:                                                                                                                        #dataDescription sözlüğünde eşleme yapar
            return next((key for key, value in basement.dataDescription.items() if value == description), None)
        except Exception as e:
            messagebox.showerror("HATA", f"Değişken açıklamasından anahtar alınırken hata: {str(e)}")
            return None
        
    def updateInfo(basement, textExplain):
        try:
            basement.textExplain.delete("1.0", tk.END)
            for line in textExplain.split("\n"):
                if ": " in line:
                    param, value = line.split(": ")
                    param_name = basement.dataDescription.get(param.strip(), param.strip())
                    basement.textExplain.insert(tk.END, param_name + "\n", ("bold",))
                    basement.textExplain.insert(tk.END, value + "\n\n")
                else:
                    basement.textExplain.insert(tk.END, line + "\n")
            basement.textExplain.tag_configure("bold", font=("TkDefaultFont", 10, "bold"))
        except Exception as e:
            messagebox.showerror("HATA", f"Bilgi güncellenirken hata: {str(e)}")


#**********************************************************************************************************************************************************************************#
#******************************************************************************USING APP (END)*************************************************************************************#
#**********************************************************************************************************************************************************************************#