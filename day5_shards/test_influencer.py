import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(os.path.dirname(__file__))

from day2_basic.models import Message
from day5_shards.strategies import UserShardManager


def test_influencer_traffic():
    print(" Welcome Back! We now have rules for our 3 servers! ")

    manager = UserShardManager(num_shards=3)

    print(
        "\nOur new rule: Every person is permanently assigned to their own specific server."
    )
    print("User_1 always goes to Server 1. User_2 goes to Server 2, etc.")

    import random

    print("\n[MORNING] A few friends show up and start chatting...")
    for friend_id in range(1, 11):
        for _ in range(5):
            user = f"User_{friend_id}"
            channel = "General_Chat"
            msg = Message(user, channel, "Morning!")
            manager.send_message(msg)

    print("Morning check on our 3 servers:")
    manager.show_shard_stats()

    print("\nResults: It looks perfectly balanced! Everyone is separated nicely.")

    print(
        "\n[AFTERNOON] An Influencer (User_999) arrives with 5,000 automated messages..."
    )

    influencer = "User_999"
    for i in range(5000):
        msg = Message(influencer, "General_Chat", f"Buy my merch! message #{i}")
        manager.send_message(msg)

    print("\nAfternoon check on our 3 servers:")
    manager.show_shard_stats()

    print("\n The Conclusion ")
    print(
        "Because our rule forces a single person to always use the exact same server,"
    )
    print(
        "if one person never stops talking, that specific server will instantly break"
    )
    print("while the other two servers sit completely empty and useless!")


if __name__ == "__main__":
    test_influencer_traffic()
