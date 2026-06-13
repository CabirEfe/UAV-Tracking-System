# UAV-Tracking-System
🚁 İHA Takip ve Otonom Kontrol Sistemi

<p align="merkez">
 <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
 <img src="https://img.shields.io/badge/OpenCV-27338e?style=for-the-badge&logo=OpenCV&logoColor=white"/>
 <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge"/>
</p>
📌 Genel Bakış

İnsansız hava araçları (İHA) için tasarlanmış otonom bir nesne ve yüz takip sistemi. Sistem, canlı kamera görüntülerini gerçek zamanlı olarak işliyor, otomatik takip komutlarını yürütüyor ve PID kontrol algoritmalarını kullanarak stabil uçuşu korudu — yaklaşık %40 daha iyi uçuş kararlılığı sağlıyor.


✨ Özellikler


🎯 Gerçek Zamanlı Yüz ve Nesne Takibi — Canlı İHA kamera görüntüsünü kullanarak hedefleri tespit eder ve takip eder
🧠 PID Kontrol Algoritması — Uçuş kararlılığını optimize eder, pozisyonsal kaymayı ~%40 azaltır
📡 Otonom Komut Yürütme — İzleme komutlarını doğrudan drone'a gönderir
🕹️ Manuel Geçersiz Kontrol Paneli — Gerçek zamanlı telemetri ve düşük gecikmeli klavye kontrolü için Pygame tabanlı arayüz
📊 Canlı Telemetri Göstergesi — Irtifayı, hızı ve konumu gerçek zamanlı olarak izleyin



🛠️ Teknoloji Yığını

BileşenTeknolojiProgramlama DiliPythonBilgisayar GörüşüOpenCVDron KontrolüDjitellopyDashboard UIPygameKontrol AlgoritmasıPID


🏗️ Sistem Mimarisi

Live Camera Feed (UAV)
        │
        ▼
  OpenCV Processing
  (Face/Object Detection)
        │
        ▼
  PID Controller
  (Calculate correction)
        │
        ▼
  Djitellopy Commands
  (Send to drone)
        │
        ▼
  Pygame Dashboard
  (Real-time telemetry)


🚀 Başlamak

Ön Koşullar

Bashpip install opencv-python
pip install djitellopy
pip install pygame

Koş

Bashpython main.py


📂 Proje Yapısı

UAV-Tracking-System/
├── main.py              # Entry point
├── tracker.py           # Face & object tracking logic
├── pid_controller.py    # PID algorithm
├── dashboard.py         # Pygame telemetry dashboard
└── README.md


📅 Zaman çizelgesi


2026 yılında kişisel yapay zeka ve robotik araştırmalarının bir parçası olarak geliştirilmiştir.




👤 Yazar

Cabir Efe


GitHub: @CabirEfe
LinkedIn: cabir-efe
E-posta: tr22cabirefe@gmail.com
