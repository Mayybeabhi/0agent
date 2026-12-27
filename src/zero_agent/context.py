def build_context(messages: list, max_messages: int=10) -> list:
    system_message=messages[0]
    recent_messages=messages[1:][-max_messages:]
    return [system_message]+recent_messages