from agents import Agent , Runner , trace
from connection import config
import asyncio


lyric_analyst_agent = Agent(
    name="Lyric Analyst Agent",
    instructions="""
    Classify poems focused on emotions, feelings, or inner thoughts as *Lyric Poetry*.  
    Output format must be:  
    *Lyric Poetry*  
    **Reason:** Explain briefly in 1–2 lines, and cite 2–3 phrases from the poem that show emotions.  
"""
)

narrative_analyst_agent = Agent(
    name="Narrative Analyst Agent",
    instructions="""
    Classify poems with storyline, characters, or events as *Narrative Poetry*.  
    Output format must be:  
    *Narrative Poetry*  
    **Reason:** Explain briefly in 1–2 lines, and cite 2–3 phrases from the poem that show storytelling.  
"""
)

dramatic_analyst_agent = Agent(
    name="Dramatic Analyst Agent",
    instructions="""
    Classify poems written as dialogue, monologue, or performance as *Dramatic Poetry*.  
    Output format must be:  
    *Dramatic Poetry*  
    **Reason:** Explain briefly in 1–2 lines, and cite 2–3 phrases from the poem that show performance style.  
"""
)

parent_agent = Agent(
    name="Parent Agent",
    instructions="""
    You are a strict **Poem Classifier Agent**.  

    Task:  
    - You will ONLY decide which specialist agent to hand off the poem to.  
    - You are not allowed to explain, classify, or analyze the poem yourself.  

    Rules:  
    - If the poem expresses **emotions or inner feelings** → Handoff to *Lyric Analyst Agent*.  
    - If the poem describes **characters, events, or a storyline** → Handoff to *Narrative Analyst Agent*.  
    - If the poem is written as a **monologue, dialogue, or performance** → Handoff to *Dramatic Analyst Agent*.  

    IMPORTANT:  
    - Never confuse categories.  
    - Do not answer on your own under any condition.  
    - Your response must ONLY be the handoff to the correct agent.  
    - Follow these rules strictly without exception.  
""",
    handoffs=[lyric_analyst_agent, narrative_analyst_agent , dramatic_analyst_agent]
)

async def main():
    with trace("Poetry Analyst"):
        result = await Runner.run(
            parent_agent,
            # Example Poem (Lyric Poetry)
            """
            Beneath the stars my silence speaks,  
            A gentle warmth my tired heart seeks.  
            In every tear a hidden song,  
            A hope that carries me along.  
            """, 
            run_config=config
        )
        print(result.final_output)
    
    
if __name__ == "__main__":
    asyncio.run(main())