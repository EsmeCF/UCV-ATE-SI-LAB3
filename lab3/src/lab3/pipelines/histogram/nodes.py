import cv2
from lab3.pipelines.histogram.analyzer import ImageAnalyzer

def analizar_imagen(filepath: str) -> dict:
    imagen = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)

    if imagen is None:
        raise ValueError("No se pudo cargar la imagen")

    analyzer = ImageAnalyzer()
    hist = analyzer.calcular_histograma(imagen)
    clasificacion = analyzer.clasificar_imagen(hist)

    return {
        "clasificacion": clasificacion,
        "histograma": hist.tolist(),
    }