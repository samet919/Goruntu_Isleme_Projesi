import cv2
import numpy as np
from tkinter import Tk, filedialog
pencere = Tk()
pencere.withdraw()
dosya_yolu = filedialog.askopenfilename(
    title="Bir fotoğraf seç",
    filetypes=[("Resim Dosyaları", "*.jpg *.jpeg *.png")]
)
if dosya_yolu:
    fotograf = cv2.imdecode(
        np.fromfile(dosya_yolu, dtype=np.uint8),
        cv2.IMREAD_COLOR
    )
    if fotograf is not None:
        siyah_beyaz = cv2.cvtColor(
            fotograf,
            cv2.COLOR_BGR2GRAY
        )
        bulanik = cv2.GaussianBlur(
            fotograf,
            (15, 15),
            0
        )
        kenarlar = cv2.Canny(
            siyah_beyaz,
            100,
            200
        )
        cv2.imshow("Orijinal Fotograf", fotograf)
        cv2.imshow("Siyah Beyaz Fotograf", siyah_beyaz)
        cv2.imshow("Bulanik Fotograf", bulanik)
        cv2.imshow("Kenar Algilama", kenarlar)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Fotograf okunamadi!")
else:
    print("Fotograf secilmedi.")