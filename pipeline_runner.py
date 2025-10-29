import subprocess #basically it waits for other commands to complete before jumping on to others
import os
from datetime import datetime

SCRIPTS = [
    "generate_data.py",
    "transform_data.py"
]

def run_pipeline():

    start_time = datetime.now()
    print(f"[{start_time.strftime('%Y-%m-%d %H:%M:%S')}]")

    #check if the script exist
    for script in SCRIPTS:
        if not os.path.exists(script):
            print(f"Error:Required Script '{script}' not found in the directory")
            return
    
    for script in SCRIPTS:
        print(f" \n --- Running step: {script}----")

        try:
            result = subprocess.run(
                ["python",script],
                check= True, # raise an exception if the script returns a non zero exception
                capture_output= True,
                text= True
            )
            print("Sucess.")

        except subprocess.CalledProcessError as e:
            print(f"Failure:Script '{script}' failed with error.")
            print("--STDOUT ---")
            print(e.stdout)
            print("---stder---")
            print(e.stderr)

            return
        except Exception as e:
            print(f"An unexpected error occurred while running {script}:{e}")
            return
        
    end_time = datetime.now()
    duration = end_time - start_time
    print(f"\n[{end_time.strftime('%Y-%m-%d %H:%M:%S')}] --- Pipeline Execution Complete!---")
    print(f"Total time taken: {duration}")
    print("\n your raw data has been generated and the summary data is ready for analysis!")

if __name__ == "__main__":
    run_pipeline()