from app.extraction import extract_policy

def test_extractor_finds_exclusion():
    result = extract_policy("Exclusions: Flood damage is not covered.", "demo.pdf")
    assert any(e.type == "Exclusion" for e in result.entities)
    assert len(result.relationships) == 1
