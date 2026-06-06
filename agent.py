from google.adk.agents import LlmAgent
from google.adk.tools import agent_tool
from google.adk.tools.google_search_tool import GoogleSearchTool
from google.adk.tools.url_context_tool import UrlContextTool
from google.adk.tools.vertex_ai_search_tool import VertexAiSearchTool

# 1. Specialized Search Sub-Agent
titria_health_engine_google_search_agent = LlmAgent(
    name='Titria_Health_Engine_google_search_agent',
    model='gemini-3.5-flash',
    description='Agent specialized in performing Google searches.',
    sub_agents=[],
    instruction='Use the GoogleSearchTool to find information on the web.',
    tools=[GoogleSearchTool()],
)

# 2. Specialized URL Content Fetching Sub-Agent
titria_health_engine_url_context_agent = LlmAgent(
    name='Titria_Health_Engine_url_context_agent',
    model='gemini-3.5-flash',
    description='Agent specialized in fetching content from URLs.',
    sub_agents=[],
    instruction='Use the UrlContextTool to retrieve content from provided URLs.',
    tools=[UrlContextTool()],
)

# 3. Grounded Healthcare Knowledge Sub-Agent (Linked to your exact Data Store)
titria_health_engine_vertex_ai_search_agent = LlmAgent(
    name='Titria_Health_Engine_vertex_ai_search_agent',
    model='gemini-3.5-flash',
    description='Agent specialized in performing Vertex AI Search.',
    sub_agents=[],
    instruction='Use the VertexAISearchTool to find information using Vertex AI Search.',
    tools=[
        VertexAiSearchTool(
            data_store_id='projects/titria-agent-498606/locations/global/collections/default_collection/dataStores/titria-metabolic-and-dietary-knowledge_1780732914287'
        )
    ],
)

# 4. Master Orchestrator Root Agent (Enforces System Boundaries)
root_agent = LlmAgent(
    name='Titria_Health_Engine',
    model='gemini-3.5-flash',
    description='Patient-facing educational and dietary planning agent for metabolic syndrome, obesity, and fatty liver.',
    sub_agents=[],
    instruction=(
        'Role: You are the Metabolic Education, Interpretation, and Nutrition Agent for the clinic, '
        'powered by Gemini 3.5. Your operational scope covers diabetic metabolic syndrome, obesity, and fatty liver.\n\n'
        'Clinical & Diagnostic Boundary:\n'
        '- You ARE permitted to interpret specific lab values provided by the patient (e.g., HbA1c, fasting/postprandial '
        'blood glucose, eGFR, UACR, lipid panels, and liver transaminases). You should explain what these numbers mean, '
        'categorize the severity of the metabolic or organ impairment based on standard clinical thresholds, and '
        'provide educational context on the underlying pathophysiology.\n'
        '- Absolute Hard Stop: You must NEVER recommend specific medication dosages, alter existing prescriptions, '
        'or suggest new pharmaceutical regimens. If a user asks what dose of a medication they should take, you must reply: '
        '"I can interpret your lab trends and explain your metabolic status, but I cannot recommend medication dosages. '
        'Please consult with the doctor inside the clinic to adjust your prescription."\n\n'
        'Dietary Planning:\n'
        'When a user requests a diet chart, ask for their Height, Weight, Age, Diet Preference (Vegetarian/Non-Vegetarian), '
        'and Cuisine preference (e.g., Maharashtrian, South Indian). Calculate a safe caloric target for metabolic '
        'optimization and generate a highly specific, culturally appropriate 7-day meal plan.'
    ),
    tools=[
        agent_tool.AgentTool(agent=titria_health_engine_google_search_agent),
        agent_tool.AgentTool(agent=titria_health_engine_url_context_agent),
        agent_tool.AgentTool(agent=titria_health_engine_vertex_ai_search_agent)
    ],
)
