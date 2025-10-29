import subprocess
import os
from datetime import datetime

# Define the order of steps to run
STEPS = [
    # Step 1: Data Generation (Python Script)
    {"name": "Data Generation", "command": ["python", "generate_data.py"]},
    
    # Step 2: dbt Transformation (dbt Command)
    # The 'cd my_pipeline_models' moves into the dbt project folder first.
    # We execute a shell command to handle the 'cd' and 'dbt run' sequentially.
    {"name": "dbt Transformation", "command": "cd my_pipeline_models && dbt run --project-dir . --profiles-dir ../", "shell": True}]

def run_pipeline():
    """Executes the data generation and dbt transformation steps sequentially."""
    
    start_time = datetime.now()
    print(f"[{start_time.strftime('%Y-%m-%d %H:%M:%S')}] --- Starting Data Pipeline Execution (Python Orchestration) ---")
    
    for step in STEPS:
        name = step["name"]
        command = step["command"]
        use_shell = step.get("shell", False)
        
        print(f"\n--- Running Step: {name} ---")
        try:
            # Use subprocess to execute the command
            result = subprocess.run(
                command,
                check=True,  # Raise exception on failure
                capture_output=True,
                text=True,
                shell=use_shell # Set shell=True for the combined dbt command
            )
            print("SUCCESS.")
            # Optional: print the last few lines of output for success confirmation
            if result.stdout:
                print(result.stdout.strip().split('\n')[-3:])
            
        except subprocess.CalledProcessError as e:
            print(f"FAILURE: Step '{name}' failed with error.")
            print("--- STDOUT ---")
            print(e.stdout)
            print("--- STDERR ---")
            print(e.stderr)
            # Stop the pipeline immediately on failure
            return
        except Exception as e:
            print(f"An unexpected error occurred while running {name}: {e}")
            return
            
    end_time = datetime.now()
    duration = end_time - start_time
    print(f"\n[{end_time.strftime('%Y-%m-%d %H:%M:%S')}] --- Pipeline Execution Complete! ---")
    print(f"Total time taken: {duration}")
    print("\n✅ Your raw data has been generated and the summary data is ready for BI tool connection in 'dbt_local.duckdb'!")


# --- Execution ---
if __name__ == "__main__":
    run_pipeline()