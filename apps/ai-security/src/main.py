from llama_index.core import VectorStoreIndex, SimpleDirectoryReader, Settings
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.ollama import Ollama
from guardrails import Guard
from pydantic import BaseModel, Field
import os

# Define the output schema for Guardrails
class SecurityResponse(BaseModel):
    validated_output: str = Field(description="The validated security advice or response.")

# 1. Load security knowledge
# Note: Ensure you are running this script from the 'apps/ai-security' directory
data_dir = "data/cve_2024"
if not os.path.exists(data_dir):
    os.makedirs(data_dir)

# Handle empty directory gracefully
documents = []
if os.path.exists(data_dir) and os.listdir(data_dir):
    documents = SimpleDirectoryReader(data_dir).load_data()

parser = SentenceSplitter(chunk_size=512)
nodes = parser.get_nodes_from_documents(documents)

# 2. Build index
index = VectorStoreIndex(nodes)

# Configure LLM
llm = Ollama(model="llama3.1:70b", request_timeout=120.0)
Settings.llm = llm

query_engine = index.as_query_engine(
    similarity_top_k=5,
)

# Update prompt to ensure JSON output for Guardrails
# This is crucial because Guard.from_pydantic expects JSON structure
qa_prompt_tmpl_str = (
    "Context information is below.\n"
    "---------------------\n"
    "{context_str}\n"
    "---------------------\n"
    "Given the context information and not prior knowledge, "
    "answer the query.\n"
    "You must return the answer in JSON format with a single key 'validated_output'.\n"
    "Query: {query_str}\n"
    "Answer: "
)
# Note: Prompt template keys may vary by LlamaIndex version, this is for standard TextQA
query_engine.update_prompts(
    {"response_synthesizer:text_qa_template": qa_prompt_tmpl_str}
)

# 3. Safety guardrails
guard = Guard.from_pydantic(output_class=SecurityResponse)

def ask_security(query: str) -> str:
    # Input sanitization
    if any(x in query.lower() for x in ["exploit", "hack", "attack"]):
        return "I provide defensive security guidance only."

    # RAG + guardrails
    if not nodes:
        return "No security data loaded. Please populate data/cve_2024."

    response = query_engine.query(query)

    # Validate the response using Guardrails
    # The response string should be JSON thanks to the prompt
    try:
        validated = guard.validate(str(response))

        # Check if validation passed and return result
        if validated.validation_passed:
            return f"{validated.validated_output}\n\nSources: {response.source_nodes}"
        else:
            return f"Response failed safety validation: {validated.error}"
    except Exception as e:
        return f"Validation error: {e}\nRaw response: {response}"

if __name__ == "__main__":
    # Example usage
    print("AI Security Expert System Initialized.")
    user_query = "How do I patch CVE-2024-1234?"
    print(f"Query: {user_query}")
    # result = ask_security(user_query) # execution requires running ollama
    # print(result)
