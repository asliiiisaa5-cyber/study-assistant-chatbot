
import json

from backend.llm import client
from backend.tools import search_pdf, summarize_pdf


# Step 1: Describe the available tools to Groq
tools = [

    # Tool 1: Search PDF
    {
        "type": "function",
        "function": {
            "name": "search_pdf",
            "description": (
                "Search the uploaded PDFs for information "
                "relevant to the user's question."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {
                        "type": "string",
                        "description": "The question to search for in the PDF."
                    }
                },
                "required": ["question"]
            }
        }
    },

    # Tool 2: Summarize PDF
    {
        "type": "function",
        "function": {
            "name": "summarize_pdf",
            "description": (
                "Create a study summary of one selected PDF. "
                "Use this when the user asks to summarize a PDF. "
                "The source must be the exact PDF filename."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "source": {
                        "type": "string",
                        "description": "The exact filename of the PDF to summarize."
                    }
                },
                "required": ["source"]
            }
        }
    }
]


# Step 2: Connect tool names to Python functions
available_functions = {
    "search_pdf": search_pdf,
    "summarize_pdf": summarize_pdf
}


# Step 3: Create the agent function
def run_agent(user_question):

    messages = [
        {
            "role": "system",
            "content": (
                "You are an educational AI assistant. "

                "Use search_pdf when the user asks "
                "questions about information in uploaded PDFs. "

                "Use summarize_pdf when the user requests "
                "a summary of a PDF. "

                "When summarizing, use the exact PDF filename "
                "provided by the user. If the filename is not "
                "provided or is unclear, ask the user which PDF "
                "they want summarized. "

                "For general conversation, answer directly."
            )
        },
        {
            "role": "user",
            "content": user_question
        }
    ]

    # Step 4: Ask Groq to decide whether to use a tool
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        tools=tools,
        tool_choice="auto",
        max_completion_tokens=500
    )

    assistant_message = response.choices[0].message

    # Step 5: Check whether Groq requested a tool
    if not assistant_message.tool_calls:
        return assistant_message.content or "I could not generate an answer."

    # Preserve the assistant's tool-call request
    messages.append(
        assistant_message.model_dump(exclude_none=True)
    )

    # Step 6: Execute the requested tools
    for tool_call in assistant_message.tool_calls:

        function_name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        print(f"Agent selected tool: {function_name}")

        function_to_call = available_functions.get(function_name)

        if function_to_call is None:
            tool_result = "Requested tool is unavailable."
        else:
            tool_result = function_to_call(**arguments)

        # Step 7: Return tool result to Groq
        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "name": function_name,
                "content": str(tool_result)
            }
        )

    # Step 8: Ask Groq to generate the final answer
    final_response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        max_completion_tokens=1000
    )

    return final_response.choices[0].message.content
