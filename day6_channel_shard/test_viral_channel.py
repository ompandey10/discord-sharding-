import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day2_basic.models import Message
from day6_channel_shard.strategies import ChannelShardManager


def test_viral_table():
    print(" Welcome to the new 'Channel-Based' system! ")

    manager = ChannelShardManager(num_shards=3)

    print("\nOur previous rule (By User) failed because one person talked too much.")
    print("Our new rule: Everyone talking in the 'Tech' channel goes to one server,")
    print("while everyone talking in the 'Sports' channel goes to another.")
    print("This should fix the influencer problem, right? Let's see.")

    print(
        "\n[MORNING] Our old Influencer shows up, but they are talking in 5 different channels!"
    )

    influencer = "User_999"
    channels = ["Tech", "Sports", "Gaming", "News", "Movies"]
    for i in range(150):
        channel_name = channels[i % len(channels)]
        msg = Message(influencer, channel_name, "Buy my merch!")
        manager.send_message(msg)

    print("Morning check on our 3 servers:")
    manager.show_shard_stats()

    print("\nResults: It worked! The Influencer's load was spread across the channels!")

    print("\n[AFTERNOON] A massive worldwide event happens: The Cricket Final!")
    print("Suddenly, 10,000 completely different people rush in...")

    for friend_id in range(1, 10001):
        user = f"User_{friend_id}"

        msg = Message(user, "Cricket_Final", "WHAT A GAME!")
        manager.send_message(msg)

    print("\nAfternoon check on our 3 servers after the viral event:")
    manager.show_shard_stats()

    print("\n The Conclusion ")
    print("Because our new rule assigns an entire channel to just one server,")
    print(
        "when an event goes entirely viral on a single channel, the server assigned to that channel collapses."
    )
    print(
        "Once again, one single server gets completely crushed while the others sit empty!"
    )


if __name__ == "__main__":
    test_viral_table()
