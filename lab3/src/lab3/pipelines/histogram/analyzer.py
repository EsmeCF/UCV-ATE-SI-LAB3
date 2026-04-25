import cv2
import numpy as np

class ImageAnalyzer:
    def calcular_histograma(self, imagen: np.ndarray) -> np.ndarray:
        hist = cv2.calcHist([imagen], [0], None, [256], [0, 256])
        return hist.flatten()

    def clasificar_imagen(self, histograma: np.ndarray) -> str:
        if histograma[:128].sum() > histograma[128:].sum():
            return "oscura"
        return "clara"