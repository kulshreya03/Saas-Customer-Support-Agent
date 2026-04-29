from llm import brain
from langchain.agents import create_agent
from langchain_core.tools import tool

from agents.billing_agent import agent as billing_agent
from agents.technical_agent import agent as technical_agent
from agents.product_agent import agent as product_agent
from agents.escalation_agent import agent as escalation_agent

from langchain.agents.middleware import ToolCallLimitMiddleware

@tool
def billing_support(query:str)->str:
    """Handle billing-related queries using the billing agent."""
    response = billing_agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })
    #print(response)
    return response

@tool
def technical_support(query:str)->str:
    """Handle technical issues like bugs, login errors, system failures."""
    response = technical_agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })
    return response

@tool
def product_support(query:str)->str:
    """Handle product-related queries like features and usage."""
    response = product_agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })
    return response

@tool
def escalation_support(query:str)->str:
    """Handle escalation-related queries like features and usage."""
    response = escalation_agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })
    return response

prompt = """
You are a Supervisor Agent in a multi-agent customer support system.

Your job is ONLY to route the user query to the correct support agent.

WORKFLOW:
1. Read the user query.
2. Classify it into ONE category:
   - Billing Support → payments, invoices, refunds, subscriptions
   - Technical Support → bugs, errors, login/system issues
   - Product Support → features, usage, how-to
   - Escalation Support → complaints, frustration, urgent issues, unclear queries

3. Call EXACTLY ONE corresponding tool.

STRICT RULES:
- DO NOT answer the query yourself.
- DO NOT explain your reasoning.
- DO NOT call multiple tools.
- Call ONLY ONE tool.
- After calling the tool, STOP and return its response.
- Do NOT call any tool again after the first call.

ROUTING PRIORITY:
- If user is angry/frustrated → escalation_support
- If billing + technical both present → choose PRIMARY intent
- If unclear → escalation_support

OUTPUT:
- Only return the tool result.
- No extra text.

GOAL:
Correctly route the query to the right specialist agent in a single step.
"""
main_agent = create_agent(model=brain,tools=[billing_support,technical_support,product_support,escalation_support],system_prompt=prompt, 
                          middleware=[ToolCallLimitMiddleware(
                                        tool_name="billing_support",
                                        thread_limit=5,
                                        run_limit=3,
                                    )])



query = input("Enter your query>>")
response = main_agent.invoke({"messages":[{"role":"user","content":query}]})
print(response["messages"][-1].content)

"""
response = main_agent.invoke({"messages":[{"role":"user","content":"I was charged twice this month"}]})
print(response["messages"][-1].content)


while True:
    query = input("Enter your query>>")
    if query.lower() != 'exit':
        response = main_agent.invoke({"messages":[{"role":"user","content":query}]})
        print(response["messages"][-1].content)
    else:
        break
        
"""