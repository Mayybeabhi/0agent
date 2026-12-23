from src.zero_agent.llm import send_message

def main():
    prompt=input("you: ")
    answer=send_message(prompt)
    print(f"0agent: {answer}")

if __name__=="__main__":
    main()