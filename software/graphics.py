import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from tkinter import messagebox, Toplevel
import tkinter as tk
from matplotlib.font_manager import FontProperties

#*************************************************************************************************************#
#***********************************GRAFİK ÇİZDİRME SINIFLARI (START)*****************************************#
#*************************************************************************************************************#
class IChart: #SOLID prensiblerine uygunluk, bağımlılığın azaltılması ve geliştilebilirlik için arayüz sınıfı kullanılmıştır.
    def plot(basement, chart, data_raw, x_column, parameters, y_labels):
        pass

class PlotChart(IChart):
    def __init__(basement, updateChartPoint):
        basement.imlec = []  #Mouse hareketini içinde barındıran listedir.
        basement.updateChartPoint = updateChartPoint  #Mouse hareket bilgisini günceller.

    def plot(basement, chart, data_raw, x_column, parameters, y_labels):
        try:
            chart.clear()  #Grafikler temizlendi.

            number_Parameter = len(parameters)  # Parametre sayısını sakladı.
            rows = int(np.ceil(np.sqrt(number_Parameter)))  #Grafik yerleşim düzeni ayarlandı.
            cols = int(np.ceil(number_Parameter / rows))  #Grafik yerleşim düzeni ayarlandı.

            basement.eksen = [] #Grafik eksenlerini tutar.
            basement.imlec = [] #İmlecin konumunu tutar.
            basement.texts = [] #Yorumlama ekranında yazan veriyi tutar.

            for i, (y_column, title) in enumerate(zip(parameters, y_labels)):
                axis = create_Charts(chart, rows, cols, i, data_raw, x_column, y_column, title)
                conf_MouseMovement(axis, basement, data_raw, x_column, y_column, title)
                

                basement.eksen.append(axis) #Grafik eksenini listeye eklendi.
                basement.imlec.append(axis.scatter([], [], color='red'))  # İmleç eklendi.
                text = axis.text(0.02, 0.95, '', transform=axis.transAxes, fontsize=8, color="black", verticalalignment='top')
                basement.texts.append(text) #Textbox eklendi.

                max_Value = data_raw[y_column].max()
                min_Value = data_raw[y_column].min()
                mean_Value = data_raw[y_column].mean()

                axis.text(0.98, 0.95, f"Max: {max_Value:.2f}\nMean: {mean_Value:.2f}\nMin: {min_Value:.2f}", 
                          transform=axis.transAxes, 
                          fontsize=8, 
                          color="black", 
                          verticalalignment='top', 
                          horizontalalignment='right')


            init_Data(basement, data_raw, x_column, parameters)
            chart.canvas.mpl_connect("motion_notify_event", basement.on_MouseMove)
        except Exception as e:
            messagebox.showerror("Hata", f"Grafikler oluşturulurken hata: {str(e)}")
    
    def on_Click(basement, event, ax, data_raw, x_column, y_column, title):
        try:
            if event.inaxes != ax: #Pencere üzerinde tıklama noktası grafik içinde mi?
                return

            form_Graphics = on_Click_create_ChartDetails(title) #Yeni pencere oluşturuldu.
            figure, form_Graphics_ax = on_Click_create_FigAxis(data_raw, x_column, y_column, title) 
            new_cursor_point, new_text = on_Click_add_CursorText(form_Graphics_ax, title)

            def on_MouseMove_New(event): 
                try:
                    if not event.inaxes: #İmleç grafik içerisinde mi 
                        return

                    x = event.xdata
                    if x is None:
                        return

                    closestXData_Index, closestXData, closestYData = on_Click_get_ClosestData(data_raw, x_column, y_column, x) #En yakın veri tutuldu.
                    on_Click_update_CursorText(new_cursor_point, new_text, closestXData, closestYData, title) #İmleç ve metin güncellendi.
                    event.canvas.draw_idle() #Yeniden çizildi.
                except Exception as e:
                    messagebox.showerror("Hata", f"Detaylı grafik mouse hareketi sırasında hata: {str(e)}")

            figure.canvas.mpl_connect("motion_notify_event", on_MouseMove_New)
            on_Click_create_Canvas(form_Graphics, figure)
        except Exception as e:
            messagebox.showerror("Hata", f"Grafik detay penceresi oluşturulurken hata: {str(e)}")

    def on_MouseMove(basement, event):
        try:
            if not event.inaxes:
                return

            x = event.xdata
            if x is None:
                return
            
            textExplain = on_Move_gen_ExplainText(basement, x) #Metin oluşturuldu.
            
            for axis, y_column, cursor_point, title, text in zip(basement.eksen, basement.parameters, basement.imlec, basement.y_labels, basement.texts): #Metin güncellendi.
                closestXData, closestYData = on_Move_get_ClosestData(basement, x, y_column)
                on_Move_update_CursorText(cursor_point, text, closestXData, closestYData, title)
            
            basement.updateChartPoint(textExplain)
            event.canvas.draw_idle()
        except Exception as e:
            messagebox.showerror("Hata", f"Mouse hareketi sırasında hata: {str(e)}")

class GraphicManagement(NavigationToolbar2Tk):
    def __init__(basement, canvas, root):
        super().__init__(canvas, root)  # Toolbar oluşturuldu.
#*************************************************************************************************************#
#***********************************GRAFİK ÇİZDİRME SINIFLARI (END)*******************************************#
#*************************************************************************************************************#





#*************************************************************************************************************#
def create_Charts(chart, rows, cols, index, data_raw, x_column, y_column, title):
    axis = chart.add_subplot(rows, cols, index + 1)  # Eksenler oluşturuldu.
    axis.plot(data_raw[x_column], data_raw[y_column])  # Grafik çizdirildi.
    axis.set_title(f"{title}", fontsize=8)
    axis.grid(True)
    axis.tick_params(axis='both', which='major', labelsize=8)
    return axis    

def conf_MouseMovement(axis, basement, data_raw, x_column, y_column, title):
    axis.figure.canvas.mpl_connect(
        "button_press_event",
        lambda event, 
        ax=axis, 
        y_col=y_column, 
        title=title: basement.on_Click(event, ax, data_raw, x_column, y_col, title)
    )

def init_Data(basement, data_raw, x_column, parameters):
    basement.data_raw = data_raw
    basement.x_column = x_column
    basement.parameters = parameters
    basement.y_labels = [param for param in parameters]
    basement.x_data = data_raw[x_column].values
    basement.y_data = {col: data_raw[col].values for col in parameters}
#*************************************************************************************************************#
def on_Click_create_ChartDetails(title):
    form_Graphics = tk.Toplevel()
    form_Graphics.title(f"Grafik Gösterimi: {title}")
    return form_Graphics

def on_Click_create_FigAxis(data_raw, x_column, y_column, title):
    figure = plt.Figure(figsize=(8, 6), dpi=100)
    form_Graphics_ax = figure.add_subplot(111)
    form_Graphics_ax.plot(data_raw[x_column], data_raw[y_column])
    form_Graphics_ax.set_title(f"{title}", fontsize=12)
    form_Graphics_ax.set_xlabel("Zaman (sn)", fontsize=10)
    form_Graphics_ax.set_ylabel(title, fontsize=10)
    form_Graphics_ax.grid(True)
    return figure, form_Graphics_ax

def on_Click_add_CursorText(axis, title):
    cursor_point = axis.scatter([], [], color='red')
    text = axis.text(0.02, 0.95, '', transform=axis.transAxes, fontsize=10, color="black", verticalalignment='top')
    return cursor_point, text

def on_Click_get_ClosestData(data_raw, x_column, y_column, x):
    closestXData_Index = np.argmin(np.abs(data_raw[x_column].values - x))
    closestXData = data_raw[x_column].values[closestXData_Index]
    closestYData = data_raw[y_column].values[closestXData_Index]
    return closestXData_Index, closestXData, closestYData

def on_Click_update_CursorText(cursor_point, text, closestXData, closestYData, title):
    cursor_point.set_offsets((closestXData, closestYData))
    text.set_text(f"{closestYData:.9f}")

def on_Click_create_Canvas(window, figure):
    canvas = FigureCanvasTkAgg(figure, master=window)
    canvas.get_tk_widget().pack(fill="both", expand=True)
    canvas.draw()
#*************************************************************************************************************#
def on_Move_gen_ExplainText(basement, x):
    textExplain = f"Zaman (sn): {x:.2f}\n"
    for y_column, title in zip(basement.parameters, basement.y_labels):
        closestXData_Index = np.argmin(np.abs(basement.x_data - x)) #En yakın x değeri
        closestYData = basement.y_data[y_column][closestXData_Index] #En yakın x değerinin y eksendeki karşılığı
        textExplain += f"{title}: {closestYData:.9f}\n" 
    return textExplain

def on_Move_get_ClosestData(basement, x, y_column):
    closestXData_Index = np.argmin(np.abs(basement.x_data - x))
    closestXData = basement.x_data[closestXData_Index]
    closestYData = basement.y_data[y_column][closestXData_Index]
    return closestXData, closestYData

def on_Move_update_CursorText(cursor_point, text, closestXData, closestYData, title):
    cursor_point.set_offsets((closestXData, closestYData))
    text.set_text(f"{closestYData:.9f}")
#*************************************************************************************************************#

