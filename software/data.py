import pandas as pd
from tkinter import messagebox

def uploadCSV(file_path):
    try:
        data = pd.read_csv(file_path)
        data.columns = [col.strip() for col in data.columns]                                    #Boş alanlar kaldırıldı.
        return data
    except Exception as e:
        messagebox.showerror("HATA", f"Dataset yüklenirken hata: {str(e)}")
        return None


#data.py dosyasının bu satırdan sonraki şu an için sadece taslak olarak oluşturuldu. Aerodinamik parametrelerin kullanılması için tasarlandı.
class IEditData:
    def process(basement, data):
        pass

class EditedData(IEditData):
    def process(basement, data):

        try:
            return data
        except Exception as e:
            messagebox.showerror("HATA", f"Aerodinamikler için: {str(e)}")
            return None
