import json

def check_hard_sleeps(pr: dict) -> bool:
    """Check for hard sleeps in the PR."""
    return any("time.sleep" in line for line in pr.get("code_lines", []))

def check_missing_assertions(pr: dict) -> bool:
    """Check for missing assertions in the PR."""
    return any("assert" not in line for line in pr.get("code_lines", []))

def check_traceability_ids(pr: dict) -> bool:
    """Check for traceability IDs in the PR."""
    return any("TICKET-" in line for line in pr.get("code_lines", []))

def demo() -> dict:
    """Run checks on a small sample PR."""
    sample_pr = {
        "code_lines": [
            "def test_function():",
            "    time.sleep(5)",  # Hard sleep
            "    assert 1 == 1",
            "    # TICKET-1234"
        ]
    }
    return {
        "hard_sleeps": check_hard_sleeps(sample_pr),
        "missing_assertions": check_missing_assertions(sample_pr),
        "traceability_ids": check_traceability_ids(sample_pr)
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
