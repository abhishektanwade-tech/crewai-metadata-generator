from crewai import Agent, Task, Crew
from .llm_client import create_llm_client

class MetadataAgentManager:
    def __init__(self, verbose: bool = True):
        self.llm = create_llm_client()
        self.verbose = verbose

    def build_metadata_agent(self):
        return Agent(
            name="Metadata Generator",
            role="Data Catalog & Metadata Engineer",
            backstory=(
                "Expert in extracting schema and metadata from files, SQL, and structured data."
            ),
            goal="Generate accurate metadata JSON from input files or DDL.",
            llm=self.llm,
            human_input_mode="NEVER",
            allow_delegation=False,
        )

    def generate_metadata(self, file_content: str):
        agent = self.build_metadata_agent()

        task = Task(
            description=f"""
You are an expert metadata generator.

Input file content:

{file_content}

Generate metadata including:
- table or file name
- columns
- inferred data types
- primary keys (if identifiable)
- description for each column
- business meaning
- sample stats if available

Provide output in JSON format.
""",
            agent=agent,
            expected_output="JSON metadata structure",
        )

        crew = Crew(agents=[agent], tasks=[task], verbose=self.verbose)
        return crew.kickoff()
