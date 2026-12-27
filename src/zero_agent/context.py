from src.zero_agent.token_counter import count_tokens


def build_context(messages: list, max_tokens: int=700)-> list:
    system_message=messages[0]
    selected_messages=[]
    total_tokens=0

    for i in range(len(messages)-1,0,-1):
        message=messages[i]
        message_tokens=count_tokens(message["content"])
        if total_tokens + message_tokens > max_tokens:
            break
        selected_messages.append(message)
        total_tokens+=message_tokens
    selected_messages.reverse()
    return [system_message]+selected_messages