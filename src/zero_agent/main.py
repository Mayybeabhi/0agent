from src.zero_agent.llm import send_message

def main():
    messages=[{"role": "system", "content": "You are 0agent, a helpful AI assistant."}]
    print("\nhii, ask me anything!, type 'exit' to quit.\n")
    while True:
        prompt=input("you: ")
        if prompt.lower().strip()=="exit":
            print("0agent: bye!")
            break
        messages.append({"role": "user", "content": prompt})
        answer=send_message(messages)
        messages.append({"role":"assistant", "content": answer})
        print(f"\n0agent: {answer}\n")
        
if __name__=="__main__":
    main()