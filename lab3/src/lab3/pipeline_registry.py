from lab3.pipelines.histogram.pipeline import create_pipeline

def register_pipelines():
    return {
        "__default__": create_pipeline(),
        "histogram": create_pipeline(),
    }