from kedro.pipeline import Pipeline, node
from lab3.pipelines.histogram.nodes import analizar_imagen

def create_pipeline(**kwargs):
    return Pipeline([
        node(
            func=analizar_imagen,
            inputs="params:image_path",
            outputs="resultado",
            name="analizar_imagen_node"
        )
    ])