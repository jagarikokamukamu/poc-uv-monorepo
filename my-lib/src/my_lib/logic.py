# my-lib/src/my_lib/logic.py


def create_message(name: str, shout: bool = False) -> str:
    """名前を受け取って挨拶を生成するコアロジック"""
    message = f"Hello, {name}! Welcome to the uv-powered app."
    return message.upper() if shout else message
