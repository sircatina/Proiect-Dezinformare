def test_import_pipeline():
    from core.pipeline import FactCheckPipeline
    pipeline = FactCheckPipeline()
    assert pipeline is not None