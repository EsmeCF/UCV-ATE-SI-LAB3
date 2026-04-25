import numpy as np
from lab3.pipelines.histogram.analyzer import ImageAnalyzer

def test_histograma():
    img = np.zeros((10,10), dtype=np.uint8)
    analyzer = ImageAnalyzer()
    assert len(analyzer.calcular_histograma(img)) == 256


def test_clasificacion_clara():
    hist = np.zeros(256)
    hist[200:] = 10  # más valores altos (claro)
    analyzer = ImageAnalyzer()
    assert analyzer.clasificar_imagen(hist) == "clara"


def test_clasificacion_oscura():
    hist = np.zeros(256)
    hist[:100] = 10  # más valores bajos (oscuro)
    analyzer = ImageAnalyzer()
    assert analyzer.clasificar_imagen(hist) == "oscura"