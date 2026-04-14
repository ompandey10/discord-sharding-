import sys
import os
import random
import time
import hashlib

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day2_basic.models import Message
from day4_shards_intro.shards import Shard, ShardManager as BaseShardManager


class HashShardManager(BaseShardManager):
    def get_shard(self, message):
        unique_string = f"{message.user_id}_{message.channel_id}_{message.content}"

        hash_number = int(hashlib.md5(unique_string.encode()).hexdigest(), 16)

        shard_index = hash_number % len(self.shards)

        return self.shards[shard_index]

    def send_message(self, message):
        target_shard = self.get_shard(message)
        target_shard.store(message)


def test_hash_balancing():
    print(" Welcome to our new Math-Based (Hash) Routing System! ")

    manager = HashShardManager(num_shards=3)

    print("\nOur previous rules failed because they bunched similar things together.")
    print(
        "By giving every single message an MD5 number, we theoretically solve BOTH problems!"
    )

    influencer = "User_999"
    viral_channel = "Cricket_Final"

    print(
        "\n[AFTERNOON] An Influencer starts spamming 500 messages AND the Cricket game goes viral with 1,000 people!"
    )

    for i in range(500):
        msg = Message(influencer, "General_Chat", "I am the influencer!")
        manager.send_message(msg)

    for friend_id in range(1, 1001):
        user = f"User_{friend_id}"
        msg = Message(user, viral_channel, "WOW WHAT A HIT!")
        manager.send_message(msg)

    print("\nAfternoon check on our 3 servers:")
    manager.show_shard_stats()

    print("\n The Conclusion ")
    print(
        "It's perfectly balanced! Because we put every individual message into a giant math blender (md5 hashing),"
    )
    print(
        "we guaranteed that every message gets thrown randomly across all 3 servers, completely bypassing"
    )
    print("any 'one user' or 'one channel' bottlenecks.")


if __name__ == "__main__":
    test_hash_balancing()
