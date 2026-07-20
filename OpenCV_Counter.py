import cv2
import numpy as np
import sys

IMG_PATH = r"D:\CountDice.bmp"
OUT_PATH = r"D:\CountDice2.bmp"

def main(thr, min_size, max_size):
    img = cv2.imread(IMG_PATH)
    if img is None:
        raise FileNotFoundError("圖片讀取失敗，請確認路徑")

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    _, mask = cv2.threshold(gray, thr, 255, cv2.THRESH_BINARY_INV)

    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    count = 0
    result = img.copy()

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        if min_size <= w <= max_size and min_size <= h <= max_size:
            cv2.rectangle(result, (x, y), (x+w, y+h), (0, 255, 0), 2)
            count += 1

    print(count)

    if count > 0:
        cv2.putText(
            result, str(count), (20, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2
        )
        cv2.imwrite(OUT_PATH, result)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print("thr min max")
        sys.exit(1)

    thr = int(sys.argv[1])
    min_size = int(sys.argv[2])
    max_size = int(sys.argv[3])

    main(thr, min_size, max_size)
