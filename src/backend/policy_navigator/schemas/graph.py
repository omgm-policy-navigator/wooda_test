from typing import Literal

from policy_navigator.schemas.common import StrictSchema


GraphNodeType = Literal["USER", "CATEGORY", "POLICY", "CONDITION", "ACTION", "TIME"]
GraphEdgeType = Literal[
    "CANDIDATE",
    "MATCHED",
    "NEEDS_CONFIRMATION",
    "FAILED",
    "BEFORE",
    "AFTER",
    "RELATED",
    "ALTERNATIVE",
    "CONFLICT",
    "REEVALUATE_AFTER",
]


class GraphNode(StrictSchema):
    id: str
    type: GraphNodeType
    label: str
    status: str | None = None


class GraphEdge(StrictSchema):
    id: str
    source: str
    target: str
    type: GraphEdgeType
    label: str | None = None


class GraphDataResponse(StrictSchema):
    nodes: list[GraphNode]
    edges: list[GraphEdge]
