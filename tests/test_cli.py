from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_dd4e63():
    raw = [" charlie ", "amber\n", "  ", "prism"]
    assert process_data(raw) == ["charlie", "amber", "prism"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
