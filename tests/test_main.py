from src.main import check_hard_sleeps, check_missing_assertions, check_traceability_ids, demo

def test_check_hard_sleeps():
    pr = {
        "code_lines": [
            "def test_function():",
            "    time.sleep(5)",  # Hard sleep
            "    assert 1 == 1",
            "    # TICKET-1234"
        ]
    }
    assert check_hard_sleeps(pr) == True

def test_check_missing_assertions():
    pr = {
        "code_lines": [
            "def test_function():",
            "    time.sleep(5)",
            "    # TICKET-1234"
        ]
    }
    assert check_missing_assertions(pr) == True

def test_check_traceability_ids():
    pr = {
        "code_lines": [
            "def test_function():",
            "    time.sleep(5)",
            "    assert 1 == 1",
            "    # TICKET-1234"
        ]
    }
    assert check_traceability_ids(pr) == True

def test_demo():
    result = demo()
    assert result == {
        "hard_sleeps": True,
        "missing_assertions": True,
        "traceability_ids": True
    }
