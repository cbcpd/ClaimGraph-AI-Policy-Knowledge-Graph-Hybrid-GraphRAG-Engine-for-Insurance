from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "claimgraphpassword"
    chroma_path: str = "./.chroma"
    collection_name: str = "insurance_policies"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

settings = Settings()
