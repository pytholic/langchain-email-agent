import subprocess

def run_agent():
    subprocess.run(["langgraph", "dev"])

if __name__ == "__main__":
    run_agent()
