from typing import TypedDict, Annotated

from dotenv import load_dotenv
load_dotenv()

from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages
# add_messages is a reducer. We can customize. Check more on this

from chains import generation_chain, reflect_chain


class MessageGraph(TypedDict) :
    messages: Annotated[list[BaseMessage], add_messages]

REFLECT="reflect"
GENERATE="generate"


def generation_node(state: MessageGraph):
    return {"messages":[generation_chain.invoke({"messages": state["messages"]})]}

def reflection_node(state: MessageGraph):
    res = reflect_chain.invoke({"messages": state["messages"]})
    return {"messages": [HumanMessage(content=res.content)]} # while updating messages we are appending human message.
# infact response will be aimessage but we are casting it as Human Message.
# Reason: we want the critique that LLM generates to be a user critique when we plug it back to LLM
# LLMs are trained for conversation and for human feedback. Once we label it as human message, we are hoping to get better msg.

# initialize graph with custom MessageState (MessageGraph)
builder = StateGraph(state_schema=MessageGraph)

# Add nodes to it
builder.add_node(GENERATE, generation_node)
builder.add_node(REFLECT, reflection_node)

# set entry point 
builder.set_entry_point(GENERATE)

def should_continue(state: MessageGraph) :
    if len(state["messages"]) > 6:
        return END
    return REFLECT

builder.add_conditional_edges(
    GENERATE,
    should_continue,
    path_map=    {
            END : END,
            REFLECT : REFLECT
        }
    
)

builder.add_edge(REFLECT, GENERATE)


graph = builder.compile()
# print(graph.get_graph().draw_mermaid())
# graph.get_graph().print_ascii()
# print(graph.get_graph().draw_mermaid_png(output_file_path="flow.png"))


if __name__=="__main__":
    print("Hello")
    inputs = {
        "messages": [
            HumanMessage(
                content="""Make this tweet better:"
                                    @LangChainAI
            — newly Tool Calling feature is seriously underrated.

            After a long wait, it's  here- making the implementation of agents across different models with function calling - super easy.

            Made a video covering their newest blog post

                                  """
            )
        ]
    }
    response = graph.invoke(inputs)
    print(response)