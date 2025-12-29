from typing import List, TypedDict, Annotated, Optional
import operator

class AgentState(TypedDict, total=False):
    question: Optional[str]
    file_path: Optional[str]
    documents: List[str]
    generation: Optional[str]
    final_answer: Optional[str] 
    is_hallucination: bool
    retries: Annotated[int, operator.add]
    steps: Annotated[List[str], operator.add]