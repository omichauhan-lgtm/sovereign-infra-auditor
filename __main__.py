import os
import sys

# Add exports to path to ensure modules can be loaded
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from framework.runner import AgentRunner

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Run the Sovereign Infrastructure Auditor")
    parser.add_argument("--domain", type=str, required=True, help="Target domain to audit")
    args = parser.parse_args()

    # Create the runner pointing to our agent.json
    agent_path = os.path.join(os.path.dirname(__file__), "agent.json")
    
    try:
        runner = AgentRunner.from_file(agent_path)
        print(f"Starting audit for {args.domain}...")
        
        # We also need to register our custom tools if the framework supports dynamic registration.
        # But for now, we just pass the input.
        result = runner.run({"target_domain": args.domain})
        print("\nAudit Complete. Report generated.")
    except Exception as e:
        print(f"Error running agent: {e}")

if __name__ == "__main__":
    main()
