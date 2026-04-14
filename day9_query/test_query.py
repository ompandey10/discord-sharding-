import sys
import os
import time

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day2_basic.models import Message
from day9_query.query_manager import QueryShardManager


def test_cross_shard_query():
    print(" Welcome to Day 9/10! The Final Nightmare of Math-Based Routing ")

    manager = QueryShardManager(num_shards=3)

    import random

    print("\n[MORNING] A nice normal, sunny morning on our servers...")

    for i in range(1, 101):
        user = f"User_{random.randint(1, 10)}"
        channel = "VIP_Chat"
        content = f"This is message #{i}"

        msg = Message(user, channel, content)
        msg.timestamp = time.time()

        time.sleep(0.0001)

        manager.send_message(msg)

    print(
        f"\nAll 100 messages for 'VIP_Chat' have been randomly thrown across {len(manager.shards)} shards."
    )
    manager.show_shard_stats()

    print("\n[LUNCH] A new user arrives:")
    print("'Hey! What were the last 10 things people said in VIP_Chat?'")

    last_10 = manager.get_last_10_messages("VIP_Chat")

    print("\n[GUARD] Here are the last 10 messages across all our shards, sorted:")
    print("--")
    for msg in last_10:
        print(f"[{msg.user_id}] says: {msg.content}")
    print("--")

    print("\n The Conclusion ")
    print(
        "Writing messages with perfectly random math is incredibly easy and safe (no hotspots!)"
    )
    print("But READING messages becomes incredibly slow and expensive!")
    print(
        "To answer one simple question ('last 10 messages'), our manager had to physically check"
    )
    print("all 3 shards, gather 100 scattered messages, manually sort them by time,")
    print("and then pass back the top 10.")
    print(
        "Imagine doing this with 10,000 shards. The system would freeze every time someone opened the chat!"
    )


if __name__ == "__main__":
    test_cross_shard_query()
