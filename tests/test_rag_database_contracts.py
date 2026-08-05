import ast
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_pgvector_dimension_and_cascade_policy_are_fixed_in_ddl_contract() -> None:
    ddl = (ROOT / "src/infra/postgres/ddl/phase-0-schema.sql").read_text(encoding="utf-8")

    assert "CREATE EXTENSION IF NOT EXISTS vector;" in ddl
    assert "embedding vector(1024)" in ddl
    assert "REFERENCES policy(id) ON DELETE CASCADE" in ddl
    assert "from_policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE" in ddl
    assert "to_policy_id BIGINT NOT NULL REFERENCES policy(id) ON DELETE CASCADE" in ddl


def test_ai_engine_interfaces_define_dependency_inversion_contracts() -> None:
    llm_source = ROOT / "src/ai-engine/ai_engine/interfaces/llm.py"
    vector_source = ROOT / "src/ai-engine/ai_engine/interfaces/vector_store.py"

    llm_tree = ast.parse(llm_source.read_text(encoding="utf-8"))
    vector_tree = ast.parse(vector_source.read_text(encoding="utf-8"))
    llm_classes = {node.name for node in llm_tree.body if isinstance(node, ast.ClassDef)}
    vector_classes = {node.name for node in vector_tree.body if isinstance(node, ast.ClassDef)}
    vector_text = vector_source.read_text(encoding="utf-8")

    assert "BaseLLMService" in llm_classes
    assert "BaseVectorStore" in vector_classes
    assert "EMBEDDING_DIMENSIONS = 1024" in vector_text
