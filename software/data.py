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
'''
Hata yönetimi: Alt hesaplama fonksiyonları hata yakalamaz; hata yukarıya iletilir ve yalnızca
EditedData.process içinde tek bir hata penceresi gösterilir. Böylece tek bir hata için art arda
birden fazla uyarı penceresi açılmaz ve hatalı (None) veri sonraki adımlara aktarılmaz.
'''

class IEditData: #SOLID prensiblerine uygunluk, bağımlılığın azaltılması ve geliştilebilirlik için arayüz sınıfı kullanılmıştır.
    def process(self, data):
        pass

class EditedData(IEditData):
    def process(self, data):
        steps = [
            ("Aerodinamik katsayılar", cal_AeroCoef),
            ("Quaternion -> Euler açıları", cal_QuattoEuler),
            ("NED koordinatları", cal_NED),
            ("Hız komponentleri", cal_VeloComp),
        ]
        for name, step in steps:
            try:
                data = step(data)
            except KeyError as e:
                messagebox.showerror("HATA", f"{name} hesaplanırken hata: dataset içinde {e} sütunu bulunamadı.")
                return None
            except Exception as e:
                messagebox.showerror("HATA", f"{name} hesaplanırken hata: {str(e)}")
                return None
        return data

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
'''
Not: Dataset içindeki ax_m_s2 / az_m_s2 değerleri ivmeölçer çıktısıdır (özgül kuvvet, gövde ekseni, z aşağı).
Düz uçuşta az ≈ -9.81 m/s2 olur; yani yerçekimi zaten ölçüme dahildir. Bu nedenle:
    Kaldırma kuvveti  L ≈ -m * az
    Sürükleme kuvveti D ≈ T - m * ax
(Küçük hücum açısı varsayımıyla gövde ekseni ile rüzgar ekseni arasındaki fark ihmal edilmiştir.)
'''
def cal_AeroCoef(data):
    #Hesaplamalarda kullanılması için verilen parametreler
    CMAC = 0.19 # Ortalama Veter Uzunluğu m
    S = 0.55 # Kanat Alanı m2
    data = cal_AirDensity(data) # Hava yoğunluğu hesaplama metodu

    # Folmüllerin elde edilimi github dosyası içerisinde README.md dosyasında yer almaktadır.
    data['CL'] = cal_AeroCoef_CL(data, S)
    data['CD'] = cal_AeroCoef_CD(data, S)
    data['Cm'] = cal_AeroCoef_Cm(data, CMAC, S)
    return data

def cal_DynamicPressure(data):
    return 0.5 * data['rho'] * data['tas_m_s']**2

def cal_AeroCoef_CL(data, S):
    return -data['mass_kg'] * data['az_m_s2'] / (cal_DynamicPressure(data) * S)

def cal_AeroCoef_CD(data, S):
    return (data['thrust_N_1'] - data['mass_kg'] * data['ax_m_s2']) / (cal_DynamicPressure(data) * S)

def cal_AeroCoef_Cm(data, CMAC, S):
    return data['mass_kg'] * (data['ax_m_s2'] + 9.81) * CMAC / (cal_DynamicPressure(data) * S)


#************************************QUATERNION DEĞERLERİ -> EULER AÇILARI************************************#
def cal_QuattoEuler(data):
    q0, qX, qY, qZ = data['quat_e0'], data['quat_ex'], data['quat_ey'], data['quat_ez']
    data['roll_rad']  = cal_QuattoEuler_ROLL (q0, qX, qY, qZ)
    data['pitch_rad'] = cal_QuattoEuler_PITCH(q0, qX, qY, qZ)
    data['yaw_rad']   = cal_QuattoEuler_YAW  (q0, qX, qY, qZ)
    return data

def cal_QuattoEuler_ROLL(q0, qX, qY, qZ):
    return np.arctan2(2 * (q0 * qX + qY * qZ), 1 - 2 * (qX**2 + qY**2))

def cal_QuattoEuler_PITCH(q0, qX, qY, qZ):
    # Sayısal yuvarlama nedeniyle değer [-1, 1] dışına taşarsa arcsin NaN üretir; bu yüzden kırpılır.
    return np.arcsin(np.clip(2 * (q0 * qY - qZ * qX), -1.0, 1.0))

def cal_QuattoEuler_YAW(q0, qX, qY, qZ):
    return np.arctan2(2 * (q0 * qZ + qX * qY), 1 - 2 * (qY**2 + qZ**2))


#**********************************************NED EKSEN TAKIMI***********************************************#
'''
Enlem/boylam dataset içinde RADYAN cinsindedir. Düz-dünya (flat-earth) yaklaşımı:
    north = (lat - lat_ref) * R_earth
    east  = (lon - lon_ref) * R_earth * cos(lat_ref)
    down  = alt_ref - alt
R_earth = 6378137 m (WGS-84 ekvator yarıçapı). 111320 m/derece değeri bu yarıçapın derece karşılığıdır;
radyan girdiyle doğrudan yarıçap kullanılmalıdır.
'''
R_EARTH = 6378137.0

def cal_NED(data):
    lat_ref, lon_ref, alt_ref = cal_NED_getRefPoints(data) #Referans noktalar elde edildi.
    data['north_m'] = cal_NED_North(data['lat_rad'], lat_ref)
    data['east_m']  = cal_NED_East (data['lon_rad'], lon_ref, lat_ref)
    data['down_m']  = cal_NED_Down (data['alt_m'], alt_ref)
    return data

def cal_NED_getRefPoints(data):
    return data['lat_rad'].iloc[0], data['lon_rad'].iloc[0], data['alt_m'].iloc[0]

def cal_NED_North(lat_rad, lat_ref):
    return (lat_rad - lat_ref) * R_EARTH

def cal_NED_East(lon_rad, lon_ref, lat_ref):
    return (lon_rad - lon_ref) * R_EARTH * np.cos(lat_ref)

def cal_NED_Down(alt_m, alt_ref):
    return alt_ref - alt_m

#*********************************************HIZ KOMPONENTLERİ************************************************#
def cal_VeloComp(data):
    data['u'] = cal_VeloComp_u(data['tas_m_s'], data['alpha_rad'], data['beta_rad'])
    data['v'] = cal_VeloComp_v(data['tas_m_s'], data['beta_rad'])
    data['w'] = cal_VeloComp_w(data['tas_m_s'], data['alpha_rad'], data['beta_rad'])
    return data

def cal_VeloComp_u(tas_m_s, alpha_rad, beta_rad):
    return tas_m_s * np.cos(alpha_rad) * np.cos(beta_rad)

def cal_VeloComp_v(tas_m_s, beta_rad):
    return tas_m_s * np.sin(beta_rad)

def cal_VeloComp_w(tas_m_s, alpha_rad, beta_rad):
    return tas_m_s * np.sin(alpha_rad) * np.cos(beta_rad)
#*************************************************************************************************************#
#*****************************************HESAPLAMALAR (END)**************************************************#
#*************************************************************************************************************#
