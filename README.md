<a name="top"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/hero-dark.svg">
  <img alt="FlightTelemetry — Uçuş kaydını aç, aerodinamiği gör. Python · Tkinter · Matplotlib · pandas" src=".github/readme/assets/hero-light.svg" width="100%">
</picture>

<p align="center">
<a href="#genel"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/nav-genel-dark.svg"><img alt="01 Genel Bakış" src=".github/readme/assets/nav-genel-light.svg"></picture></a>
<a href="#nasil"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/nav-nasil-dark.svg"><img alt="02 Nasıl Çalışır" src=".github/readme/assets/nav-nasil-light.svg"></picture></a>
<a href="#kurulum"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/nav-kurulum-dark.svg"><img alt="03 Kurulum" src=".github/readme/assets/nav-kurulum-light.svg"></picture></a>
<a href="#hesaplar"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/nav-hesaplar-dark.svg"><img alt="04 Hesaplamalar" src=".github/readme/assets/nav-hesaplar-light.svg"></picture></a>
<a href="#gelistirme"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/nav-gelistirme-dark.svg"><img alt="05 Geliştirme" src=".github/readme/assets/nav-gelistirme-light.svg"></picture></a>
</p>

<a href="pics/fig01-ac-sec-incele.png"><img alt="FlightTelemetry ana ekranı: solda log dosyası, parametre listesi ve imleç değerleri; sağda hava hızı, irtifa, CL ve CD grafikleri" src="pics/fig01-ac-sec-incele.png" width="100%"></a>
<p align="right"><sub><code>FIG. 01</code> &nbsp;AÇ · SEÇ · İNCELE &nbsp;·&nbsp; dataset_1.csv, t = 45 s</sub></p>

<br>

<a name="genel"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/sec-genel-dark.svg">
  <img alt="01 — Genel Bakış" src=".github/readme/assets/sec-genel-light.svg" width="100%">
</picture>

**FlightTelemetry** (uygulama içindeki adıyla BYG2), bir hava aracının uçuş telemetri kaydını okuyan ve zamana göre inceleyen bir masaüstü uygulaması. CSV biçimindeki log dosyasını açarsın, uygulama ölçülen değerlerden hava yoğunluğunu, aerodinamik katsayıları, Euler açılarını, NED konumunu ve gövde hız bileşenlerini hesaplar. Ölçülen ve hesaplanan parametrelerden istediklerini seçersin, hepsi ortak bir zaman ekseninde yan yana çizilir.

İmleç bütün grafiklerde aynı anı gösterir. Bir parametrenin bir andaki değerini, aynı andaki hava hızı ya da irtifayla birlikte okumak için grafikler arasında gidip gelmen gerekmez.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/stats-dark.svg">
  <img alt="Log dosyasından 24 sütun · 13 hesaplanan parametre · 50 Hz örnek kayıt · 3 örnek uçuş" src=".github/readme/assets/stats-light.svg" width="100%">
</picture>

<div align="right"><sub><a href="#top">↑ BAŞA DÖN</a></sub></div>

<a name="nasil"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/sec-nasil-dark.svg">
  <img alt="02 — Nasıl Çalışır" src=".github/readme/assets/sec-nasil-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/flow-dark.svg">
  <img alt="Veri akışı: CSV log → pandas → data.py hesapları → Matplotlib → Arayüz; Arayüz ↔ İmleç" src=".github/readme/assets/flow-light.svg" width="100%">
</picture>

<table>
<tr>
<td width="50%" valign="top">

**Ekran**

| Bölüm | İşlev |
|:--|:--|
| <kbd>CSV dosyası aç…</kbd> | Log dosyasını yükler, kayıt sayısı, süre ve kayıt hızını gösterir |
| <kbd>Parametreler</kbd> | Çoklu seçim, arama kutusuyla süzülür |
| <kbd>İmleç</kbd> | İmlecin altındaki an ve her grafiğin o andaki değeri |
| <kbd>Kaydır</kbd> <kbd>Yakınlaştır</kbd> | Grafikler birlikte kayar ve yakınlaşır |
| <kbd>Sıfırla</kbd> <kbd>Kaydet…</kbd> | İlk görünüme döner · grafikleri PNG olarak kaydeder |

</td>
<td width="50%" valign="top">

**Fare ile**

| Hareket | Sonuç |
|:--|:--|
| <kbd>grafik üzerinde gezin</kbd> | Tüm grafiklerde imleç aynı ana gider |
| <kbd>grafikten çık</kbd> | İmleç gizlenir, değerler temizlenir |
| <kbd>çift tıkla</kbd> | Grafik ayrı ve büyük bir pencerede açılır |
| <kbd>1–3 parametre</kbd> | Grafikler alt alta, tam genişlikte |
| <kbd>4 ve üzeri</kbd> | İki, dokuzdan sonra üç sütun |

</td>
</tr>
</table>

<a href="pics/fig02-ayrinti-penceresi.png"><img alt="Kaldırma katsayısı CL için ayrıntı penceresi: başlıkta min, ortalama ve maksimum, altta grafik kontrolleri" src="pics/fig02-ayrinti-penceresi.png" width="100%"></a>
<p align="right"><sub><code>FIG. 02</code> &nbsp;AYRINTI PENCERESİ &nbsp;·&nbsp; kaldırma katsayısı CL</sub></p>

<details>
<summary><code>02.1</code> <b>Log sütunları</b> <sub>· CSV başlığı · 24 sütun</sub></summary>
<br>

Dosyanın ilk satırı sütun adlarını taşır. `time_sn` zorunludur, hesaplamalar aşağıdaki adları bekler.

| Sütun | Ekranda | Birim |
|:--|:--|:--|
| `time_sn` | Zaman | s |
| `ctrlong` `ctrlatr` | Boylamsal · yatış kontrol durumu | — |
| `ax_m_s2` `ay_m_s2` `az_m_s2` | X · Y · Z ivmesi (ivmeölçer, gövde ekseni) | m/s² |
| `p_rad_s` `q_rad_s` `r_rad_s` | Yatış · dikilme · sapma hızı | rad/s |
| `quat_e0` `quat_ex` `quat_ey` `quat_ez` | Duruş quaternion'u | — |
| `alpha_rad` `beta_rad` | Hücum açısı α · kayış açısı β | rad |
| `tas_m_s` | Gerçek hava hızı | m/s |
| `de_rad` `dr_rad` `da_rad` | Elevatör · dümen · kanatçık açısı | rad |
| `mass_kg` | Kütle | kg |
| `thrust_N_1` | İtki | N |
| `lat_rad` `lon_rad` | Enlem · boylam | rad |
| `alt_m` | İrtifa | m |

</details>

<details>
<summary><code>02.2</code> <b>Hesaplanan parametreler</b> <sub>· 13 sütun · listede ölçülenlerin ardından</sub></summary>
<br>

| Sütun | Ekranda | Kaynak |
|:--|:--|:--|
| `rho` | Hava yoğunluğu (kg/m³) | `alt_m` |
| `CL` `CD` `Cm` | Kaldırma · sürükleme · moment katsayısı | ivme, kütle, itki, hız, ρ |
| `roll_rad` `pitch_rad` `yaw_rad` | Euler açıları φ · θ · ψ | quaternion |
| `north_m` `east_m` `down_m` | NED konumu, ilk kayda göre | enlem, boylam, irtifa |
| `u` `v` `w` | Gövde hız bileşenleri (m/s) | `tas_m_s`, α, β |

Formüller: [`/04 Hesaplamalar`](#hesaplar)

</details>

<div align="right"><sub><a href="#top">↑ BAŞA DÖN</a></sub></div>

<a name="kurulum"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/sec-kurulum-dark.svg">
  <img alt="03 — Kurulum" src=".github/readme/assets/sec-kurulum-light.svg" width="100%">
</picture>

<table>
<tr>
<td width="33%" valign="top">

**`1` Gereksinimler**

Python 3.7 ve üzeri, Tkinter ile birlikte.<br>
Windows ve macOS kurulumlarında Tkinter hazır gelir.

</td>
<td width="33%" valign="top">

**`2` Kütüphaneler**

```bash
pip install numpy pandas matplotlib
```

</td>
<td width="33%" valign="top">

**`3` Çalıştır**

```bash
cd software
python main.py
```

<kbd>CSV dosyası aç…</kbd> ile `resources/` içinden bir log seç.

</td>
</tr>
</table>

<details>
<summary><code>03.1</code> <b>Sanal ortamla kurulum</b> <sub>· kütüphaneleri sisteme kurmadan</sub></summary>
<br>

```bash
python -m venv env
env\Scripts\activate          # macOS / Linux: source env/bin/activate
pip install numpy pandas matplotlib
python software/main.py
```

</details>

<details>
<summary><code>03.2</code> <b>Sorun giderme</b> <sub>· 4 yaygın durum</sub></summary>
<br>

| Belirti | Kontrol et |
|:--|:--|
| `No module named 'tkinter'` | Linux'ta Tkinter ayrı pakettir: `sudo apt install python3-tk` |
| `Dosyada 'time_sn' (zaman) sütunu bulunamadı` | CSV'nin ilk satırı başlık mı, ayraç virgül mü? [`02.1`](#nasil) sütun adlarını kontrol et. |
| `… hesaplanırken hata: dataset içinde '…' sütunu bulunamadı` | Hesap için gereken sütun eksik. Hata hangi sütunun eksik olduğunu yazar. |
| Grafikler yavaşlıyor | Çok sayıda grafik seçili. Her grafik 7500 nokta çizer, gerekmeyenlerin seçimini kaldır. |

</details>

<div align="right"><sub><a href="#top">↑ BAŞA DÖN</a></sub></div>

<a name="hesaplar"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/sec-hesaplar-dark.svg">
  <img alt="04 — Hesaplamalar" src=".github/readme/assets/sec-hesaplar-light.svg" width="100%">
</picture>

Bütün hesaplar `software/data.py` içinde, log yüklenirken bir kez yapılır. Uçağa ait sabitler: kanat alanı **S = 0.55 m²**, ortalama veter **c = 0.19 m**. Dinamik basınç her satırda `q = ½ρV²` ile, gerçek hava hızından hesaplanır.

| Parametre | Formül |
|:--|:--|
| Hava yoğunluğu | `ρ = 1.225 · (1 − 0.0065·h / 288.16)^4.2561` |
| Kaldırma katsayısı | `CL = −m·a_z / (q·S)` |
| Sürükleme katsayısı | `CD = (T − m·a_x) / (q·S)` |
| Moment katsayısı | `Cm = m·(a_x + g)·c / (q·S)` &nbsp;<sub>yaklaşık, bkz. 04.2</sub> |
| Euler açıları | quaternion → φ, θ, ψ |
| NED konumu | `north = Δφ·R` · `east = Δλ·R·cos φ₀` · `down = h₀ − h` |
| Gövde hızları | `u = V cos α cos β` · `v = V sin β` · `w = V sin α cos β` |

<details>
<summary><code>04.1</code> <b>Hava yoğunluğu</b> <sub>· ISA troposfer modeli</sub></summary>
<br>

```math
\rho = \rho_0 \left(1 - \frac{L\,h}{T_0}\right)^{\frac{g M}{R L} - 1}
```

| Sabit | Değer |
|:--|:--|
| `ρ₀` deniz seviyesi yoğunluğu | 1.225 kg/m³ |
| `T₀` deniz seviyesi sıcaklığı | 288.16 K |
| `L` sıcaklık gradyanı (0–11 km) | 0.0065 K/m |
| `g` · `M` · `R` | 9.80665 m/s² · 0.0289644 kg/mol · 8.314472 J/(mol·K) |

Üs `gM/(RL) − 1 ≈ 4.2561`. Kaynak: Anderson, J. D. (1999). *Aircraft Performance and Design*, Appendix A.

</details>

<details>
<summary><code>04.2</code> <b>Aerodinamik katsayılar</b> <sub>· ivmeölçer okumasından kuvvete</sub></summary>
<br>

`ax_m_s2` ve `az_m_s2` ivmeölçer çıktısıdır: gövde ekseninde, z aşağı yönde ölçülen özgül kuvvet. Yerçekimi ölçüme dahildir, düz uçuşta `a_z ≈ −9.81 m/s²` okunur. Küçük hücum açısı varsayımıyla:

```math
L \approx -m\,a_z \qquad D \approx T - m\,a_x \qquad C_L = \frac{L}{\tfrac12 \rho V^2 S} \qquad C_D = \frac{D}{\tfrac12 \rho V^2 S}
```

Örnek uçuşlarda ortalama `CL ≈ 0.51`, `CD ≈ 0.02` çıkar.

**Cm hakkında.** Gerçek yunuslama momenti katsayısı `Cm = I_yy·q̇ / (½ρV²·S·c)` ile bulunur ve uçağın yunuslama atalet momentini (`I_yy`) gerektirir. Bu değer logda yer almadığı için uygulamadaki `Cm`, proje gereksinimini karşılamak üzere tutulan yaklaşık bir değerdir. Fiziksel bir moment katsayısı olarak yorumlanmamalı.

Kaynak: Anderson, J. D. (1999). *Aircraft Performance and Design*. McGraw-Hill.

</details>

<details>
<summary><code>04.3</code> <b>Quaternion → Euler açıları</b> <sub>· ZYX sırası</sub></summary>
<br>

```math
\phi = \operatorname{atan2}\big(2(q_0q_1 + q_2q_3),\ 1 - 2(q_1^2 + q_2^2)\big)
```

```math
\theta = \arcsin\big(2(q_0q_2 - q_3q_1)\big)
```

```math
\psi = \operatorname{atan2}\big(2(q_0q_3 + q_1q_2),\ 1 - 2(q_2^2 + q_3^2)\big)
```

Yuvarlama hatası `arcsin` argümanını [−1, 1] dışına taşırsa değer kırpılır, grafikte boşluk oluşmaz.

Kaynak: Kuipers, J. B. (1999). *Quaternions and Rotation Sequences*. Princeton University Press.

</details>

<details>
<summary><code>04.4</code> <b>NED konumu</b> <sub>· düz dünya yaklaşımı · ilk kayıt referans</sub></summary>
<br>

Enlem ve boylam logda **radyan** cinsindendir. Referans, logun ilk satırıdır. `R = 6 378 137 m` (WGS-84 ekvator yarıçapı).

```math
\text{north} = (\varphi - \varphi_0)\,R \qquad \text{east} = (\lambda - \lambda_0)\,R\cos\varphi_0 \qquad \text{down} = h_0 - h
```

Sık görülen `111 320 m` çarpanı derece başına mesafedir; radyan girdiyle kullanılırsa sonuç yaklaşık 57 kat küçük çıkar.

Kaynak: Farrell, J. A., & Barth, M. (1999). *The Global Positioning System and Inertial Navigation*. McGraw-Hill.

</details>

<details>
<summary><code>04.5</code> <b>Gövde hız bileşenleri</b> <sub>· u · v · w</sub></summary>
<br>

```math
u = V\cos\alpha\cos\beta \qquad v = V\sin\beta \qquad w = V\sin\alpha\cos\beta
```

Kaynak: Etkin, B., & Reid, L. D. (1996). *Dynamics of Flight: Stability and Control*. Wiley.

</details>

<div align="right"><sub><a href="#top">↑ BAŞA DÖN</a></sub></div>

<a name="gelistirme"></a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/sec-gelistirme-dark.svg">
  <img alt="05 — Geliştirme" src=".github/readme/assets/sec-gelistirme-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/specs-dark.svg">
  <img alt="Teknik özellikler: Python 3.7+, Tkinter ttk, Matplotlib TkAgg, pandas NumPy, CSV girdi, ISA troposfer, S 0.55 m², c 0.19 m, NED düz dünya, Temmuz 2024" src=".github/readme/assets/specs-light.svg" width="100%">
</picture>

<details>
<summary><code>05.1</code> <b>Proje yapısı</b></summary>
<br>

```
FlightTelemetry
├── software/
│   ├── main.py         giriş noktası · yüksek DPI ayarı
│   ├── interface.py    ana pencere: kenar çubuğu, parametre listesi, imleç tablosu
│   ├── graphics.py     grafik çizimi, imleç, grafik kontrolleri, ayrıntı penceresi
│   ├── data.py         CSV okuma ve bütün hesaplar
│   └── theme.py        renkler, yazı tipi, Tkinter ve Matplotlib stilleri
├── resources/
│   ├── dataset_1–3.csv                       örnek uçuşlar · 150 · 130 · 110 s
│   └── BYG-2-Screenshots_and_Descriptions.pdf   ilk sürümün ekran görüntüleri
├── pics/               ekran görüntüleri (FIG. 01–02)
└── .github/readme/     README içeriği (project.json) · görseller kaantium/kaantium_template kit ile üretilir
```

</details>

<details>
<summary><code>05.2</code> <b>Yeni parametre ekle</b> <sub>· 3 adım</sub></summary>
<br>

1. **Hesapla.** `data.py` içinde sütunu üreten bir fonksiyon yaz ve `EditedData.process` içindeki `steps` listesine ekle. Hata yakalamaya gerek yok, `process` hatayı tek bir pencerede gösterir.
2. **Adlandır.** `interface.py` → `dataNaming()` sözlüğüne sütun adını ve ekranda görünecek adı ekle. Eklemezsen liste sütunun ham adını gösterir.
3. **Belgele.** Formülü bu README'deki [`/04`](#hesaplar) tablosuna ekle.

</details>

<details>
<summary><code>05.3</code> <b>Sürüm notları</b> <sub>· v1 2024 · v2 2026</sub></summary>
<br>

**v2 · 2026**

- [x] CL ve CD ivmeölçer okumasına göre düzeltildi, yerçekimi iki kez sayılmıyor
- [x] NED konumunda radyan / derece birim hatası giderildi
- [x] Hesap hataları tek pencerede, eksik sütunun adıyla gösteriliyor
- [x] Arayüz yeniden tasarlandı: kenar çubuğu, arama, imleç tablosu, ortak zaman ekseni
- [x] İmleç blitting ile çiziliyor, fare hareketinde figür yeniden çizilmiyor
- [x] Ayrıntı penceresi çift tıklamayla açılıyor, yüksek DPI ekran desteği

**v1 · Temmuz 2024**

- [x] CSV log okuma, parametre seçimi ve zaman grafikleri
- [x] Hava yoğunluğu, aerodinamik katsayılar, Euler açıları, NED, hız bileşenleri
- [x] Grafik üzerinde imleç ve ayrıntı penceresi

</details>

<br>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset=".github/readme/assets/footer-dark.svg">
  <img alt="KAANTIUM — Her proje bir element." src=".github/readme/assets/footer-light.svg" width="100%">
</picture>
