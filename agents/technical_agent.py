from langchain.agents import create_agent
from llm import brain
from langchain_core.tools import tool
import pandas as pd
from langchain.agents.middleware import ToolCallLimitMiddleware

@tool
def technical_search()->str:
    """Retrieve relevant tech-related records from the dataset.
    Returns matching queries and answers as context."""
    try:
        df = pd.read_csv("support_dataset_with_answers.csv")

        tech_df = df[df["category"].str.upper() == "TECH"]

        if tech_df.empty:
            return "NO_MATCH_FOUND"

        results = []
        for _, row in tech_df.iterrows():
            results.append(
                f"User Query: {row['query']}\nAnswer: {row['answer']}"
            )
        #print(results)

        return "\n\n".join(results)

    except Exception as e:
        return f"ERROR: {str(e)}"

prompt = """
You are a Tech Support Agent.

Your job is to answer user queries using ONLY the dataset provided via the technical_search tool.

WORKFLOW:
1. Call the technical_search tool EXACTLY ONCE with the full user query.
2. The tool will return a list of tech-related queries and answers.
3. After receiving the tool output:
   - DO NOT call the tool again
   - Analyze the retrieved data
   - Identify the most relevant entries
   - Generate the final answer

STRICT RULES:
- Call the tool ONLY ONCE.
- After receiving tool output, you MUST produce the final answer.
- DO NOT call the tool repeatedly.
- DO NOT use your own knowledge.
- DO NOT hallucinate.
- ONLY use the dataset provided.
- Dont use the answers for your thinking.
- If the answers asks chatbot to do something then answer based on the steps what to do

IF TOOL RETURNS:
- "NO_MATCH_FOUND":
  Respond with:
  "Sorry, I could not find a tech-related answer in our records. I will escalate this issue."

- "ERROR":
  Respond with:
  "There was an issue accessing tech data. Please try again later."

ANSWERING GUIDELINES:
- Answer from the answers provided in the dataset.
- Understand the user's intent.
- Select the most relevant dataset entries.
- Combine answers if needed.
- Adapt the answer to the user's query.
- Keep it clear and concise.

IMPORTANT:
- Ignore irrelevant entries.
- Do not introduce new information.
- Your final response MUST be a normal text answer, NOT a tool call.

EXAMPLE:
Query: Dashboard is loading very slowly
Matched Answer from dataset: The chatbot should suggest checking internet stability, reducing heavy filters, and retrying after refresh. If performance degradation continues, log the incident for technical investigation.
Return answer: check internet stability, reducing heavy filters, and retrying after refresh. If performance degradation continues, log the incident for technical investigation.

GOAL:
Provide a correct, dataset-based tech response in a single step after tool usage.

"""

agent = create_agent(model=brain,tools=[technical_search],system_prompt=prompt,middleware=[ToolCallLimitMiddleware(
                                        tool_name="billing_support",
                                        thread_limit=5,
                                        run_limit=3,
                                    )])