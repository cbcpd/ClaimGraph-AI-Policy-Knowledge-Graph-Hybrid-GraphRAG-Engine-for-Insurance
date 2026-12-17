from typing import Literal
from pydantic import BaseModel, Field

EntityType = Literal["Policy", "Clause", "Exclusion", "Endorsement", "Claim", "Beneficiary"]

class ExtractedEntity(BaseModel):
    id: str
    type: EntityType
    name: str
    description: str = ""
    source_text: str = ""

class ExtractedRelationship(BaseModel):
    source_id: str
    target_id: str
    type: Literal["CONTAINS", "EXCLUDES", "MODIFIES", "RELATES_TO"]

class PolicyExtraction(BaseModel):
    policy_name: str = "Untitled policy"
    entities: list[ExtractedEntity] = Field(default_factory=list)
    relationships: list[ExtractedRelationship] = Field(default_factory=list)
