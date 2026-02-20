from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import SystemMessage, HumanMessage
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
import os
import asyncio

# Load environment variables from .env
load_dotenv()

system_prompt_path = os.getenv("SYSTEM_PROMPT_PATH")

ae_sdtm_file_path = os.getenv("AE_SDTM_FILE_PATH")

async def ClinicalTrialDataAgent (user_question:str) -> dict:

    """
    Function that takes a user question about the AE SDTM dataset and uses and LLM to
    return a target column and filter value
    
    :param user_question: Questions about the AE SDTM dataset
    :type user_question: str
    :return: JSON return containing a target column and filter value for a AE SDTM data set
    :rtype: dict
    """ 

    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4.1-mini",temperature=0)

    client = MultiServerMCPClient(
        {
            "number_of_subjects" : {
                "transport" : "stdio",
                "command" : "python",
                "args" : ["/mnt/c/Users/jhamb/OneDrive/Desktop/MCP_practice/src/tool_server.py"]
            }
        }
    )

    tools = await client.get_tools()

    agent = create_agent(llm,
                         system_prompt =  SystemMessage(open(system_prompt_path).read()),
                         tools = tools)

    result = await agent.ainvoke(
    {"messages": [HumanMessage(user_question)]}
)
    
    return(result['messages'][-1].content)


    
if __name__ == "__main__":
    response = asyncio.run(ClinicalTrialDataAgent("Can you tell me the number of subjects who had adverse events of moderate severity"))
    print(response)
