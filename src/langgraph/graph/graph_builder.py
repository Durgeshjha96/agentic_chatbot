from langgraph.graph import StateGraph
from src.langgraph.state.state import State
from langgraph.graph import StateGraph,START,END
from src.langgraph.nodes.basic_chatbot import BasicChatBotNode
from src.langgraph.tools.search_tools import get_tools,create_tool_node
from langgraph.prebuilt import tools_condition,ToolNode
from src.langgraph.nodes.chatbot_with_tool_web import Chatbotwithtoolweb
class GraphBuilder:
    def __init__(self,model):
        self.llm=model
        self.graph_builder=StateGraph(State)
    def basic_chatbot_build_graph(self):
        """
        Build a basic chatbot graph using Langgraph
        This method initialize a chatbot using the 'BasicChatbotNode' class
        and integrates it into the graph . The chatbot node is set as both the
        entry and exit point of the Graph
        """
        self.basic_chatbot_node=BasicChatBotNode(self.llm)
        self.graph_builder.add_node("chatbot",self.basic_chatbot_node.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END) 
    def chatbot_with_tools_build_graph(self):
        """
        Build an advanced chatbot with tool integration
        This method create a chatbot graph that includes both a chatbot node
        and a tool node.It defines toos,initializes the chatbot with tool
        capabilities and set up a condition and direct edges between nodes.
        The chatbot node is set as a entry point
        """
        tools=get_tools()
        tool_node=create_tool_node(tools)
        llm=self.llm
        obj_chat_bot=Chatbotwithtoolweb(llm)
        chatbot_node=obj_chat_bot.create_chatbot(tools)

        self.graph_builder.add_node("chatbot",chatbot_node)
        self.graph_builder.add_node("tools",tool_node)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_conditional_edges("chatbot",tools_condition)
        self.graph_builder.add_edge("tools","chatbot")
        #self.graph_builder.add_edge("chatbot",END)

    def setup_graph(self,usecase:str):
        """
        Sets up the graph for the selected use case
        """
        if usecase =="Basic Chatbot":
            self.basic_chatbot_build_graph()
        if usecase=="Chatbot with Web":
            self.chatbot_with_tools_build_graph()
        return self.graph_builder.compile()