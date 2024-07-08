from tkinter import Tk, messagebox
from data import EditedData
from interface import BYG2

def main():
    try:
        root = Tk()                                                 #Pencere tanımlandı
        editData = EditedData()                                     #Aerodinamik parametreler için planlandı
        app = BYG2(root,editData)                                   #Uygulama tanımlandı. Arayüz oluşturuldu.
        root.mainloop()
    except Exception as e:
        messagebox.showerror("HATA", f"HATA: {str(e)}")

if __name__ == "__main__":
    main()
