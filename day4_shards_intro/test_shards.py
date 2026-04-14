import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(os.path.dirname(__file__))

from day2_basic.models import Message
from day4_shards_intro.shards import ShardManager


def test_multiple_shards():
    print(" Welcome to our new sharding system! ")

    manager = ShardManager(num_shards=3)

    print("\nOur Security Guard (Manager) is standing out front.")
    print(
        "However... we haven't given the guard any rules yet on where to send people."
    )
    print("So when we hand a message to the guard:")

    user = "User_1"
    channel = "General_Chat"
    content = "Hello from the new shards!"
    msg = Message(user, channel, content)

    manager.send_message(msg)

    print("\n The End of the Day ")

    manager.show_shard_stats()

    print("\nConclusion: Our shards are completely separate now (No Global Storage).")
    print(
        "But until we give the guard (ShardManager) instructions on *where* people should go (routing),"
    )
    print("nobody is actually able to deliver any messages!")


if __name__ == "__main__":
    test_multiple_shards()
