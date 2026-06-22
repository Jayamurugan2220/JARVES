import asyncio
from agents.main_agent import MainJarvisAgent
import os
from dotenv import load_dotenv

load_dotenv()

async def interactive_mode():
    print(r"""
       __  ___  ______ _    ______________ 
      / / /   |/ __ \ | / /  _/ ___/
 __  / / / /| / /_/ / |/ // / \__ \ 
/ /_/ / / ___ / _, _/|  // / ___/ / 
\____/ /_/  |_\/ |_| |_/___//____/  
=========================================
JARVIS Core CLI interface activated.
Type 'exit' or 'quit' to shutdown.
""")
    
    agent = MainJarvisAgent()
    
    while True:
        try:
            user_input = input("\nSir > ")
            if user_input.lower() in ["exit", "quit", "shutdown"]:
                print("[JARVIS] Powering down. Goodbye, Sir.")
                break
                
            if not user_input.strip():
                continue
                
            response = await agent.execute(user_input)
            
            # Print response clearly
            print(f"\n[JARVIS] {response.get('message', 'No response generated.')}")
            
        except KeyboardInterrupt:
            print("\n[JARVIS] Emergency shutdown sequence initiated.")
            break
        except Exception as e:
            print(f"\n[System Error] {e}")

if __name__ == "__main__":
    asyncio.run(interactive_mode())
