# Yazılım

Ana README: [`../README.md`](../README.md)

| Dosya | İçerik |
|:--|:--|
| `main.py` | Giriş noktası. Yüksek DPI ayarı, pencere ve uygulamanın oluşturulması |
| `interface.py` | `BYG2` ana pencere: kenar çubuğu, dosya yükleme, parametre listesi ve arama, imleç tablosu |
| `graphics.py` | `PlotChart` grafik çizimi ve imleç · `ChartControls` kaydır / yakınlaştır / sıfırla / kaydet · `DetailWindow` ayrıntı penceresi |
| `data.py` | `uploadCSV` okuma · `EditedData.process` hesap adımları: hava yoğunluğu, CL · CD · Cm, Euler, NED, u · v · w |
| `theme.py` | Renkler, yazı tipi, sayı biçimi, Tkinter ve Matplotlib stilleri |

```
main
└── BYG2 (interface.py)
    ├── fileLoad → fileProcess → uploadCSV, EditedData.process (data.py)
    ├── listUpdate · chart_ADDandDelete · clearSelection
    ├── chart_Redraw → PlotChart.plot (graphics.py)
    ├── updateInfo        ← PlotChart imleç geri çağrısı
    └── openDetail → DetailWindow
```
