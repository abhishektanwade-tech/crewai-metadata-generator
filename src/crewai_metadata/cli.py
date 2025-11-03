import argparse
from .file_loader import load_file_content
from .agent_manager import MetadataAgentManager

def main():
    parser = argparse.ArgumentParser(description="CrewAI Metadata Generator CLI")
    parser.add_argument("file", help="Path to the file to extract metadata from")
    parser.add_argument("--sample-rows", type=int, default=10, help="Number of rows to sample for tabular files")
    parser.add_argument("--no-verbose", dest="verbose", action="store_false", help="Disable verbose logging from Crew")

    args = parser.parse_args()

    file_content = load_file_content(args.file, sample_rows=args.sample_rows)

    mgr = MetadataAgentManager(verbose=args.verbose)
    print("✅ LLM connected. Starting Crew...")
    result = mgr.generate_metadata(file_content)
    print("\n\n🧠 Extracted Metadata JSON:\n")
    print(result)

if __name__ == "__main__":
    main()
