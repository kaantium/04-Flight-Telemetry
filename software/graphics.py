import numpy as np
from matplotlib.backends.backend_tkagg import NavigationToolbar2Tk
import matplotlib.pyplot as plt
from tkinter import messagebox, Tk

class IChart:
    def plot(basement, object, data_raw, x_column, y_columns, y_labels):
        pass

class PlotChart(IChart):
    def __init__(basement, updateChartPoint):
        basement.imlec = []                                                                         #Mouse hareketini içinde barındıran liste
        basement.updateChartPoint = updateChartPoint                                                #Mouse bilgisini günceller

    def plot(basement, object, data_raw, x_column, y_columns, y_labels):
        try:
            object.clear()                                                              #Grafikler temizlendi.

            number_Parameter = len(y_columns)                                           #Parametre sayısını sakladı.
            rows = int(np.ceil(np.sqrt(number_Parameter)))
            cols = int(np.ceil(number_Parameter / rows))                                #Grafik düzeni ayarlandı.
            
            basement.eksen = []
            basement.imlec = []
            
            for i, (y_column, title) in enumerate(zip(y_columns, y_labels)):
                axis = object.add_subplot(rows, cols, i + 1)                            #Grafik ekseni oluşturuldu.
                axis.plot(data_raw[x_column], data_raw[y_column])                       #Grafik çizdirildi.
                axis.set_title(f"{title}", fontsize=8)
                axis.grid(True)
                axis.tick_params(axis='both', which='major', labelsize=8)
                basement.eksen.append(axis)                                             #Grafikler listesine ekledi.
                basement.imlec.append(axis.scatter([], [], color='red'))                #Grafik üzerinde imleçin hareketine bağlı gösterilen nokta gösterildi.

            basement.data_raw = data_raw
            basement.x_column = x_column
            basement.y_columns = y_columns
            basement.y_labels = y_labels
            basement.x_data = data_raw[x_column].values
            basement.y_data = {col: data_raw[col].values for col in y_columns}
            object.canvas.mpl_connect("motion_notify_event", basement.on_MouseMove)
        except Exception as e:
            messagebox.showerror("Hata", f"Grafikler oluşturulurken hata: {str(e)}")

    def on_MouseMove(basement, event):
        try:
            if not event.inaxes:                                                                        #İmleç grafik üzerinde mi?
                return

            x = event.xdata                                                                             #İmlecin komunu al
            textExplain = f"Zaman (sn): {x:.2f}\n"
            for i, (axis, y_column, cursor_point, title) in enumerate(zip(basement.eksen, basement.y_columns, basement.imlec, basement.y_labels)):
                if event.xdata is None:                                                                 #Grafikte zaman birimi gösteriliyor mu?
                    continue

                closestXData_Index = np.argmin(np.abs(basement.x_data - event.xdata))
                closestXData = basement.x_data[closestXData_Index]
                closestYData = basement.y_data[y_column][closestXData_Index]
                cursor_point.set_offsets((closestXData, closestYData))
                textExplain += f"{title}: {closestYData:.9f}\n"                                         #En yakın noktaya göre y eksenindeki değer.



            basement.updateChartPoint(textExplain)
            event.canvas.draw_idle()

        except Exception as e:
            messagebox.showerror("Hata", f"Mouse hareketi sırasında hata: {str(e)}")

class GraphicManagement(NavigationToolbar2Tk):
    def __init__(basement, canvas, root):
        super().__init__(canvas, root)                                                                  #Toolbar oluşturuldu.
        
        

def graphics_Plotting(data):
    try:
        data_for_Yaxis = data.columns[1:]

        total_DataRow = len(data_for_Yaxis)                                                             #Y ekseninde sütunların sayısını saklar
        fig, eksen = plt.subplots(total_DataRow, 1, figsize=(15, total_DataRow * 4), sharex=True)       #total_DataRow=satır sayısı, 1 sütun, figsize grafik boyutu,sharex=True grafik x ekseni tüm grafiklerde ortak
        
        if total_DataRow == 1:
            eksen = [eksen]                                                                             #Parametre var mı?

        for ax, var in zip(eksen, data_for_Yaxis):
            ax.plot(data['time_sn'], data[var])
            ax.set_title(var, fontsize=8)
            ax.grid(True) 
            ax.set_xlim(data['time_sn'].min(), data['time_sn'].max())
            ax.set_ylim(data[var].min() - 0.05 * abs(data[var].min()), data[var].max() + 0.05 * abs(data[var].max()))

        plt.xlabel('Zaman (sn)', fontsize=8)
        plt.tight_layout() #grafik yerleşimde çakışmayı önler
        plt.show()
    except Exception as e:
        messagebox.showerror("HATA", f"Grafikler çizilirken hata: {str(e)}")
