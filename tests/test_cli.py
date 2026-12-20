from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_40c3bc():
    raw = [" beacon ", "echo\n", "  ", "cache"]
    assert process_data(raw) == ["beacon", "echo", "cache"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
