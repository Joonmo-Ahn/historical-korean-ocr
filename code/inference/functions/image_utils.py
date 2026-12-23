# Binarization of the page with Otsu's threshold for the second pass of the Kuk-Hanmun detector.
# Origin: functions/image_utils.py of the code folder of the service (copy of 2025-02-19)
# Changes with respect to the origin: only img2binary is kept (the other functions draw figures); its body is unchanged.
#
import cv2
import mmcv


def img2binary(path):
    if isinstance(path, str):
        image = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    else:
        image = mmcv.bgr2gray(path)
    print(image.shape)
    # image = cv2.resize(image, None, fx=3.0, fy=3.0, interpolation=cv2.INTER_CUBIC)
    threshold_value = 152  # 픽셀 값 threshold_value 이상은 흰색, 이하는 검은색
    max_value = 255        # 흰색 (binary 변환 시 최대 값)
    # _, binary_image = cv2.threshold(image, threshold_value, max_value, cv2.THRESH_BINARY)
    _, binary_image = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    # binary_image = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_MEAN_C, 
    #                                      cv2.THRESH_BINARY, 11, 2)
    # binary_image = cv2.resize(binary_image, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
    img = mmcv.gray2bgr(binary_image)
    print(img.shape)
    return img
