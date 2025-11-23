import os
from agents import Runner
from agent import get_agent
from tools import _read_user_profile, read_user_profile, update_user_profile

def test_agent_memory():
    print("Testing Agent Memory...")
    
    # 1. Reset profile
    if os.path.exists("user_profile.json"):
        os.remove("user_profile.json")
    
    agent = get_agent()
    
    # 2. Test New User Flow
    print("\n--- Test 1: New User Flow ---")
    result1 = Runner.run_sync(agent, "My name is Alice.")
    print(f"User: My name is Alice.\nAgent: {result1.final_output}")
    
    # Check if profile updated
    profile = _read_user_profile()
    if profile.get("name") == "Alice" or "Alice" in str(profile):
        print("PASS: Name saved to profile.")
    else:
        print(f"FAIL: Name not saved. Profile: {profile}")

    # 3. Test Context Update
    print("\n--- Test 2: Context Update ---")
    result2 = Runner.run_sync(agent, "I like coding in Python.")
    print(f"User: I like coding in Python.\nAgent: {result2.final_output}")
    
    profile = _read_user_profile()
    if "Python" in str(profile):
        print("PASS: Preference saved to profile.")
    else:
        print(f"FAIL: Preference not saved. Profile: {profile}")

    # 4. Test Persistence (New Agent Instance)
    print("\n--- Test 3: Persistence ---")
    agent2 = get_agent()
    result3 = Runner.run_sync(agent2, "What is my name?")
    print(f"User: What is my name?\nAgent: {result3.final_output}")
    
    if "Alice" in str(result3.final_output):
        print("PASS: Agent recalled name.")
    else:
        print(f"FAIL: Agent failed to recall name. Response: {result3.final_output}")

if __name__ == "__main__":
    try:
        test_agent_memory()
    except Exception as e:
        print(f"An error occurred: {e}")
