import networkx as nx
from neo4j import GraphDatabase
from app.config import settings
from app.schemas import PolicyExtraction

class GraphStore:
    def __init__(self):
        self.graph = nx.MultiDiGraph()
        self.driver = None
        try:
            self.driver = GraphDatabase.driver(
                settings.neo4j_uri,
                auth=(settings.neo4j_user, settings.neo4j_password),
            )
            self.driver.verify_connectivity()
        except Exception:
            self.driver = None

    def add_extraction(self, extraction: PolicyExtraction):
        for entity in extraction.entities:
            props = entity.model_dump()
            self.graph.add_node(entity.id, **props)
            if self.driver:
                with self.driver.session() as session:
                    session.run(
                        "MERGE (n:Entity {id: $id}) SET n += $props",
                        id=entity.id, props=props
                    )
        for rel in extraction.relationships:
            self.graph.add_edge(rel.source_id, rel.target_id, type=rel.type)
            if self.driver:
                with self.driver.session() as session:
                    session.run(
                        "MATCH (a:Entity {id: $source_id}), (b:Entity {id: $target_id}) "
                        "MERGE (a)-[r:RELATED_TO {type: $type}]->(b)",
                        source_id=rel.source_id, target_id=rel.target_id, type=rel.type
                    )

    def as_dict(self):
        return {
            "nodes": [{"id": node_id, **data} for node_id, data in self.graph.nodes(data=True)],
            "edges": [{"source": source, "target": target, **data}
                      for source, target, data in self.graph.edges(data=True)],
        }

graph_store = GraphStore()
