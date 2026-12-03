import sys
from tkinter import Tk, messagebox
from data import EditedData
from interface import BYG2


def enable_HighDPI():
    '''Windows'ta ekran ölçeklendirmesi (%125, %150...) varken yazıların bulanık görünmesini engeller.'''
    if sys.platform != "win32":
        return
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass


def main():
    try:
        enable_HighDPI()
        root = Tk()                                                 #Pencere tanımlandı
        editData = EditedData()                                     #Aerodinamik parametreler için planlandı
        app = BYG2(root, editData)                                  #Uygulama tanımlandı. Arayüz oluşturuldu.
        root.mainloop()
    except Exception as e:
        messagebox.showerror("HATA", f"HATA: {str(e)}")

if __name__ == "__main__":
    main()
