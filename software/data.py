import numpy as np
import pandas as pd
from tkinter import messagebox


#*************************************************************************************************************#
#*****************************************DOSYA YÜKLEME (START)***********************************************#
#*************************************************************************************************************#
def uploadCSV(file_path):
    try:
        data = pd.read_csv(file_path)
        data.columns = [col.strip() for col in data.columns]  # Boş alanlar kaldırıldı.
        return data
    except Exception as e:
        messagebox.showerror("HATA", f"Dataset yüklenirken hata: {str(e)}")
        return None
#*************************************************************************************************************#
#*****************************************DOSYA YÜKLEME (END)*************************************************#
#*************************************************************************************************************#



#*************************************************************************************************************#
#*****************************************HESAPLAMALAR (START)************************************************#
#*************************************************************************************************************#
class IEditData: #SOLID prensiblerine uygunluk, bağımlılığın azaltılması ve geliştilebilirlik için arayüz sınıfı kullanılmıştır.
    def process(basement, data):
        pass

class EditedData(IEditData):
    def process(basement, data):
        try:
            data = cal_AeroCoef(data)
            data = cal_QuattoEuler(data)
            data = cal_NED(data)
            data = cal_VeloComp(data)
            return data
        except Exception as e:
            messagebox.showerror("HATA", f"Veriler işlenirken hata: {str(e)}")
            return None
        
#********************************************HAVA YOĞUNLUĞU***************************************************#
def cal_AirDensity(data):
    '''
    Formül => ρ = ρ0 * (1 - ( L * h / T0))^(((g * M)/(R * L)) - 1)
        ρ = HAVA YOĞUNLUĞU (kg/m3)
        ρ0 = DENİZ SEVİYESİNDEKİ HAVA YOĞUNLUĞU (kg/m3) : Uluslararası Standart Atmosfer (ISA) modeline göre deniz seviyesindeki hava yoğunluğu 1.225 kg/m3 kabul edilmiştir. 
               KAYNAK: Anderson, J. D. (1999). Aircraft Performance and Design. Tata McGraw-Hill Edition 2010, Appendix A, Page 546.
        L = TROPOSFERDE SICAKLIK GRADYANI : Bu gradyan, troposferin alt kısımlarında (0-11 km arasında) sıcaklığın her metre yükselme başına 0.0065 K azalmasını ifade eder.
               KAYNAK: Eken, A., Acar H., Tolun S. (2008). Uçak Performans Hesaplamaları için Yazılım Geliştirilmesi. II. Ulusal Havacılık ve Uzay Konferansı, 15-17 Ekim, 2008, İTÜ,İstanbul, Turkey, Page 5.
        h = YÜKSEKLİK (m): Dataset içerisinden irtifa değeri alınır.
        T0 = DENİZ SEVİYESİNDEKİ SICAKLIK SEVİYESİ (K): Uluslararası Standart Atmosfer (ISA) modeline göre deniz seviyesindeki sıcaklık seviyesi 288.16 K kabul edilmiştir. 
               KAYNAK: Anderson, J. D. (1999). Aircraft Performance and Design. Tata McGraw-Hill Edition 2010, Appendix A, Page 546.
        g = YER ÇEKİMİ İVMESİ : 9.80665 m/s2
        M = MOLAR KÜTLE : 0.0289644 kg/mol
        R = EVRENSEL GAZ SABİTİ : 8.314472 j/(mol*K)
               KAYNAK: Bingöl F., Rüzgar enerji sistemleri için hava yoğunluğunun hesaplanması, Politeknik Dergisi, 21(2): 273-281, (2018)., Page 274.
    '''

    data['rho'] = 1.225 * (1 - 0.0065 * data['alt_m'] / 288.16)**4.2561

    return data


#****************************************AERODİNAMİK KATSAYILAR***********************************************#
def cal_AeroCoef(data):
    try:
        #Hesaplamalarda kullanılması için verilen parametreler
        CMAC = 0.19 # Ortalama Veter Uzunluğu m
        S = 0.55 # Kanat Alanı m2
        data = cal_AirDensity(data) # Hava yoğunluğu hesaplama metodu

        # Folmüllerin elde edilimi github dosyası içerisinde README.md dosyasında yer almaktadır.
        data['CL'] = cal_AeroCoef_CL(data, S)
        data['CD'] = cal_AeroCoef_CD(data, S)
        data['Cm'] = cal_AeroCoef_Cm(data, CMAC, S)
        return data
    except Exception as e:
        messagebox.showerror("HATA", f"Aerodinamik katsayılar hesaplanırken hata: {str(e)}")
        return None
   
def cal_AeroCoef_CL(data, S):
    try:
        return data['mass_kg'] * (data['az_m_s2'] + 9.81) / (0.5 * data['rho'] * data['tas_m_s']**2 * S)
    except Exception as e:
        messagebox.showerror("HATA", f"CL hesaplanırken hata: {str(e)}")
        raise
 
def cal_AeroCoef_CD(data, S):
    try:
        return data['thrust_N_1'] / (0.5 * data['rho'] * data['tas_m_s']**2 * S)
    except Exception as e:
        messagebox.showerror("HATA", f"CD hesaplanırken hata: {str(e)}")
        raise
    
def cal_AeroCoef_Cm(data, CMAC, S):
    try:
        return data['mass_kg'] * (data['ax_m_s2'] + 9.81) * CMAC / (0.5 * data['rho'] * data['tas_m_s']**2 * S)
    except KeyError as e:
        messagebox.showerror("HATA", f"Cm hesaplanırken anahtar hatası: {str(e)}")
        raise
    except Exception as e:
        messagebox.showerror("HATA", f"Cm hesaplanırken hata: {str(e)}")
        raise


#************************************QUATERNION DEĞERLERİ -> EULER AÇILARI************************************#
def cal_QuattoEuler(data):
    try:

        data['roll_rad'] = cal_QuattoEuler_ROLL     (data['quat_e0'], data['quat_ex'], data['quat_ey'], data['quat_ez'])
        data['pitch_rad'] = cal_QuattoEuler_PITCH   (data['quat_e0'], data['quat_ex'], data['quat_ey'], data['quat_ez'])
        data['yaw_rad'] = cal_QuattoEuler_YAW       (data['quat_e0'], data['quat_ex'], data['quat_ey'], data['quat_ez'])

        return data
    except Exception as e:
        messagebox.showerror("HATA", f"Quaternion değerleri Euler açılarına dönüştürülürken hata: {str(e)}")
        return None
    
def cal_QuattoEuler_ROLL(q0, qX, qY, qZ):
    try:
        return np.arctan2(2 * (q0 * qX + qY * qZ), 1 - 2 * (qX**2 + qY**2))
    except Exception as e:
        messagebox.showerror("HATA", f"Roll açısı hesaplanırken hata: {str(e)}")
        raise

def cal_QuattoEuler_PITCH(q0, qX, qY, qZ):
    try:
        return np.arcsin(2 * (q0 * qY - qZ * qX))
    except Exception as e:
        messagebox.showerror("HATA", f"Pitch açısı hesaplanırken hata: {str(e)}")
        raise

def cal_QuattoEuler_YAW(q0, qX, qY, qZ):
    try:
        return np.arctan2(2 * (q0 * qZ + qX * qY), 1 - 2 * (qY**2 + qZ**2))
    except Exception as e:
        messagebox.showerror("HATA", f"Yaw açısı hesaplanırken hata: {str(e)}")
        raise


#**********************************************NED EKSEN TAKIMI***********************************************#
def cal_NED(data):
    try:
        lat_ref, lon_ref, alt_ref = cal_NED_getRefPoints(data) #Referans noktalar elde edildi.
        
        data['north_m'] = cal_NED_North (data['lat_rad'], lat_ref)
        data['east_m']  = cal_NED_East  (data['lon_rad'], lon_ref, lat_ref)
        data['down_m']  = cal_NED_Down  (data['alt_m'], alt_ref)
        return data
    except Exception as e:
        messagebox.showerror("HATA", f"NED koordinatları hesaplanırken hata: {str(e)}")
        return None

def cal_NED_getRefPoints(data):
    try:
        lat_ref = data['lat_rad'].iloc[0]
        lon_ref = data['lon_rad'].iloc[0]
        alt_ref = data['alt_m'].iloc[0]
        return lat_ref, lon_ref, alt_ref
    except Exception as e:
        messagebox.showerror("HATA", f"Referans noktaları alınırken hata: {str(e)}")
        raise

def cal_NED_North(lat_rad, lat_ref):
    try:
        return (lat_rad - lat_ref) * 111320
    except Exception as e:
        messagebox.showerror("HATA", f"Kuzey koordinatı hesaplanırken hata: {str(e)}")
        raise

def cal_NED_East(lon_rad, lon_ref, lat_ref):
    try:
        return (lon_rad - lon_ref) * (40075000 * np.cos(lat_ref) / 360)
    except Exception as e:
        messagebox.showerror("HATA", f"Doğu koordinatı hesaplanırken hata: {str(e)}")
        raise

def cal_NED_Down(alt_m, alt_ref):
    try:
        return alt_ref - alt_m
    except Exception as e:
        messagebox.showerror("HATA", f"Aşağı koordinatı hesaplanırken hata: {str(e)}")
        raise
    
#*********************************************HIZ KOMPONENTLERİ************************************************#
def cal_VeloComp(data):
    try:
        data['u'] = cal_VeloComp_u(data['tas_m_s'], data['alpha_rad'], data['beta_rad'])
        data['v'] = cal_VeloComp_v(data['tas_m_s'], data['beta_rad'])
        data['w'] = cal_VeloComp_w(data['tas_m_s'], data['alpha_rad'], data['beta_rad'])
        
        return data
    except Exception as e:
        messagebox.showerror("HATA", f"Hava aracı hız komponentleri hesaplanırken hata: {str(e)}")
        return None

def cal_VeloComp_u(tas_m_s, alpha_rad, beta_rad):
    try:
        return tas_m_s * np.cos(alpha_rad) * np.cos(beta_rad)
    except Exception as e:
        messagebox.showerror("HATA", f"u komponenti hesaplanırken hata: {str(e)}")
        raise

def cal_VeloComp_v(tas_m_s, beta_rad):
    try:
        return tas_m_s * np.sin(beta_rad)
    except Exception as e:
        messagebox.showerror("HATA", f"v komponenti hesaplanırken hata: {str(e)}")
        raise

def cal_VeloComp_w(tas_m_s, alpha_rad, beta_rad):
    try:
        return tas_m_s * np.sin(alpha_rad) * np.cos(beta_rad)
    except Exception as e:
        messagebox.showerror("HATA", f"w komponenti hesaplanırken hata: {str(e)}")
        raise
#*************************************************************************************************************#
#*****************************************HESAPLAMALAR (END)**************************************************#
#*************************************************************************************************************#