from models import Message
from server import ChatServer


def test_basic_system():
    print("Welcome to our Chat App (Single Server)")
    print("We are opening the doors for a small group of friends.")

    server = ChatServer()

    for i in range(1, 11):
        user = f"User_{i}"
        channel = "General_Chat"
        content = "Hey everyone! How is it going?"

        msg = Message(user, channel, content)

        server.send_message(msg)
        print(f"[{user}] dropped a message in [{channel}]")

    print("\n End of the Day ")
    server.stats()


if __name__ == "__main__":
    test_basic_system()
