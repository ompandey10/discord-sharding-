import time
import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day2_basic.models import Message
from day2_basic.server import ChatServer


def simulate_huge_crowd():
    print(" Opening the Server for the Big Event ")

    server = ChatServer()

    print("\nSuddenly, 50,000 people rush in to talk about the Cricket Final!")

    start_time = time.time()

    for i in range(1, 5001):
        user = f"User_{i}"
        channel = "Cricket_Match_Final"
        content = "WHAT A COMEBACK! DID YOU SEE THAT?!"

        msg = Message(user, channel, content)

        server.send_message(msg)

        if i % 1000 == 0:
            print(f"... {i} people have shouted their messages ...")

    end_time = time.time()
    time_taken = end_time - start_time

    print("\n The Rush is Over ")
    server.stats()
    print(
        f"Time taken to write down 50,000 messages on one notepad: {time_taken:.4f} seconds."
    )

    list_memory_size = sys.getsizeof(server.messages)
    total_memory = list_memory_size + sum(
        sys.getsizeof(m.content) for m in server.messages
    )

    print(f"Memory (paper) used up by the notes: ~{total_memory / 1024:.2f} Kilobytes.")

    print("\n The Real Problem: Finding Things in a Massive Pile ")
    print(
        "Now, let's try to find 'User_49999's message in this massive stack of notes..."
    )

    search_start = time.time()

    found = False
    for note in server.messages:
        if note.user_id == "User_49999":
            found = True
            break

    search_end = time.time()
    print(
        f"Time taken to search through the massive pile: {search_end - search_start:.5f} seconds."
    )

    print(
        "\nConclusion: Just writing things down is fast, but storing it all in one spot eats up memory,"
    )
    print(
        "and searching through a single, giant stack of notes becomes visibly slower as it grows!"
    )


if __name__ == "__main__":
    simulate_huge_crowd()
