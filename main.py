from deepagents import create_deep_agent
from langchain_openai import ChatOpenAI
# Assumption: opensearch_tools contains functions wrapping opensearch-py
from my_custom_toolkit import opensearch_tools 

# 1. Define the System Prompt (Master)
# This corresponds to the updated text in Section 4.1, delegating to the expert.
master_instructions = """
You are a Senior Technical Lead responsible for generating comprehensive system analysis reports.
You coordinate a specialized `opensearch-expert-agent` to retrieve data.
... (rest of prompt from Section 4.1)
"""

# 2. Define Sub-Agents
# This corresponds to the new text in Section 5.1
opensearch_expert_prompt = """
You are an OpenSearch Data Expert and Systems Engineer.
Your sole purpose is to interact with the OpenSearch cluster to retrieve data.
... (rest of prompt from Section 5.1)
"""

opensearch_sub_agent = {
    "name": "opensearch-expert-agent",
    "description": "Executes DSL queries, checks indices, and manages OpenSearch data.",
    "system_prompt": opensearch_expert_prompt,
    "tools": opensearch_tools, # Give the specific cluster tools ONLY to this agent
}

critique_sub_agent = {
    "name": "critique-agent",
    "description": "Critiques the final report for accuracy against the raw data.",
    "system_prompt": "You are a senior technical editor...", # From Section 5.2
    # No tools provided, implying file-system only access
}

# 3. Instantiate the Deep Agent
model = ChatOpenAI(model="gpt-4o")

agent = create_deep_agent(
    model=model,
    tools=, # Master has NO direct OpenSearch access, forcing delegation
    system_prompt=master_instructions,
    subagents=[opensearch_sub_agent, critique_sub_agent]
)

# 4. Execution
# The input message triggers the prompt's "Phase 1"
result = agent.invoke({
    "messages": [{"role": "user", "content": "Analyze the error rate distribution in the 'production-logs' index."}]
})
