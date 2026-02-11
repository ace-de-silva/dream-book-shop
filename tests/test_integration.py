import pandas as pd
from analysis_engine import AnalysisEngine
from visualizer import Visualizer


def test_full_flow(capsys):
    df = pd.DataFrame({
        "title": ["A"],
        "author": ["X"],
        "publisher": ["P"],
        "isbn": ["1"],
        "language": ["EN"],
        "year": [2020]
    })

    engine = AnalysisEngine(df)
    result = engine.top_authors()

    vis = Visualizer()
    vis.render(result, chart_type="console")

    captured = capsys.readouterr()
    assert "X" in captured.out
