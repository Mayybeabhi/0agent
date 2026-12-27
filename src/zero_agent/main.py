from src.zero_agent.llm import send_message
from src.zero_agent.memory import save_memory, load_memory
from src.zero_agent.context import build_context
from src.zero_agent.token_counter import count_tokens

def main():
    messages = load_memory()

    if not messages:
        messages = [{"role": "system", "content": "You are 0Agent, a helpful AI assistant."}]
    print("\nhii, ask me anything!, type 'exit' to quit.\n")
    while True:
        prompt=input("you: ")
        if prompt.lower().strip()=="exit":
            print("0agent: bye!")
            break
        messages.append({"role": "user", "content": prompt})
        context = build_context(messages)
        answer = send_message(context)
        messages.append({"role":"assistant", "content": answer})
        print(f"\n0agent: {answer}\n")
        save_memory(messages)
        
if __name__=="__main__":
    main()