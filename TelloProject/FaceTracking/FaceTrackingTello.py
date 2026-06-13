from Utlis import *
import cv2

w, h = 360, 240
pid = [0.3, 0.2, 0]  # Eğer drone çok titrerse ortadaki 0.5'i 0.4 yap.
pError = 0

startFlight = False  # Güvenlik için başta kapalı

myDrone = intializeTello()

while True:

    # Görüntüyü Al
    img = telloGetFrame(myDrone, w, h)

    # Yüzü Bul
    img, info = findFace(img)  # 'c' yerine 'info' demek daha anlaşılır (center ve area döner)

    # Takip Et (PID Kontrolü)
    # startFlight True ise komut gönderir, yoksa göndermez
    if startFlight:
        pError = trackFace(myDrone, info, w, pid, pError)
    else:
        # Uçuş başlamadıysa motorları durdur/sabit tut
        myDrone.send_rc_control(0, 0, 0, 0)

    cv2.imshow("MyResult", img)

    # KLAVYE KONTROLÜ
    key = cv2.waitKey(1) & 0xFF

    if key == ord('t'):  # 't' ile kalkış
        myDrone.takeoff()
        startFlight = True

    if key == ord('l'):  # 'l' ile iniş
        myDrone.land()
        startFlight = False

    if key == ord('q'):  # 'q' ile kapat
        myDrone.land()
        break