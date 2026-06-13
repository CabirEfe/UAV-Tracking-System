from djitellopy import Tello
import cv2
import numpy as np


def intializeTello():
    myDrone = Tello()
    myDrone.connect()
    myDrone.for_back_velocity = 0
    myDrone.left_right_velocity = 0
    myDrone.up_down_velocity = 0
    myDrone.yaw_velocity = 0
    myDrone.speed = 0
    print(f"Batarya: {myDrone.get_battery()}%")
    myDrone.streamoff()
    myDrone.streamon()
    return myDrone


def telloGetFrame(myDrone, w=360, h=240):
    myFrame = myDrone.get_frame_read()
    myFrame = myFrame.frame
    img = cv2.resize(myFrame, (w, h))
    return img


def findFace(img):
    faceCascade = cv2.CascadeClassifier("Face.xml")
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Burası değişti:
    faces = faceCascade.detectMultiScale(
        imgGray,
        scaleFactor=1.2,  # 1.1'den 1.2'ye
        minNeighbors=10,  # 4'ten 8'e
        minSize=(60, 60)  # Minimum boyut eklendi
    )

    myFacesListC = []
    myFaceListArea = []

    for (x, y, w, h) in faces:
        area = w * h

        # Çok küçük algılamaları atla
        if area < 2000:
            continue

        cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)
        cx = x + w // 2
        cy = y + h // 2
        cv2.putText(img, str(area), (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)
        myFacesListC.append([cx, cy])
        myFaceListArea.append(area)

    if len(myFaceListArea) != 0:
        i = myFaceListArea.index(max(myFaceListArea))
        return img, [myFacesListC[i], myFaceListArea[i]]
    else:
        return img, [[0, 0], 0]


def trackFace(myDrone, info, w, pid, pError):
    # info[0] = [cx, cy] (Merkez Noktaları)
    # info[1] = area (Yüz Alanı)

    area = info[1]
    x, y = info[0]
    fb = 0  # İleri-Geri Hızı (Forward-Back)

    # --- PID İLE DÖNÜŞ (YAW) HESAPLAMA ---
    error = x - w // 2  # Yüzün merkezden sapması
    speed = pid[0] * error + pid[1] * (error - pError)

    # Dönüş hızını sınırla (-100 ile 100 arası)
    speed = int(np.clip(speed, -60, 60))

    # --- MESAFE KONTROLÜ (İLERİ-GERİ) ---
    # Alan 6000 ile 7500 arasındaysa drone durur (Güvenli Bölge)
    fbRange = [6000, 7500]

    if area > fbRange[1]:
        fb = -10  # Yüz çok büyük, geri git
    elif area < fbRange[0] and area != 0:
        fb = 10  # Yüz çok küçük, ileri gel

    # --- GÜVENLİK FRENİ ---
    # Eğer yüz hiç yoksa (x=0), drone havada asılı kalsın.
    if x == 0:
        speed = 0
        error = 0
        fb = 0

    # Komutları Drone'a gönder
    # send_rc_control(sol_sag, ileri_geri, yukari_asagi, donus)
    myDrone.send_rc_control(0, fb, 0, speed)

    return error