import pytest
from pydantic import ValidationError
from app.schemas import PolicyExtraction, ExtractedEntity

def test_valid_entity():
    assert ExtractedEntity(id="1", type="Policy", name="Demo").type == "Policy"

def test_invalid_type_rejected():
    with pytest.raises(ValidationError):
        ExtractedEntity(id="1", type="Unknown", name="Bad")

def test_empty_extraction():
    assert PolicyExtraction().entities == []
