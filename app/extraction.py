import re
from uuid import uuid4
from app.schemas import PolicyExtraction, ExtractedEntity, ExtractedRelationship

def extract_policy(text: str, filename: str) -> PolicyExtraction:
    # Deterministic demo extractor. Replace with an LLM structured-output adapter.
    policy_id = str(uuid4())
    entities = [ExtractedEntity(
        id=policy_id, type="Policy", name=filename,
        description="Policy document", source_text=text[:500]
    )]
    relationships = []
    patterns = [
        ("Exclusion", r"(?im)^\s*(?:exclusions?|not covered)\s*[:\-]?\s*(.+)$"),
        ("Clause", r"(?im)^\s*(?:coverage|benefits?|clauses?)\s*[:\-]?\s*(.+)$"),
        ("Endorsement", r"(?im)^\s*endorsement\s*[:\-]?\s*(.+)$"),
    ]
    for entity_type, pattern in patterns:
        for match in re.finditer(pattern, text):
            value = match.group(1).strip()
            if not value:
                continue
            entity_id = str(uuid4())
            entities.append(ExtractedEntity(
                id=entity_id, type=entity_type, name=value[:120],
                description=value, source_text=match.group(0)[:500]
            ))
            rel_type = ("EXCLUDES" if entity_type == "Exclusion" else
                        "MODIFIES" if entity_type == "Endorsement" else "CONTAINS")
            relationships.append(ExtractedRelationship(
                source_id=policy_id, target_id=entity_id, type=rel_type
            ))
    return PolicyExtraction(policy_name=filename, entities=entities, relationships=relationships)
