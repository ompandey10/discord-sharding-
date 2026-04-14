import sys
import os
import time
import random
import hashlib

sys.path.append(os.path.dirname(__file__))

from day2_basic.models import Message
from day4_shards_intro.shards import Shard, ShardManager as BaseShardManager
from day7_hash_shard.strategies import HashShardManager
from day8_advanced.advanced_manager import AdvancedShardManager
from day9_query.query_manager import QueryShardManager


class FinalSystem:
    def __init__(self, num_shards=3):
        self.manager = QueryShardManager(num_shards)

    def simulate_normal_day(self, num_messages=1000):
        print(f"\n Simulating Normal Day with {num_messages} messages ")
        for i in range(num_messages):
            user_id = f"User_{random.randint(1, 100)}"
            channel_id = f"Channel_{random.randint(1, 20)}"
            content = f"Normal message {i}"
            msg = Message(user_id, channel_id, content)
            msg.timestamp = time.time()
            self.manager.send_message(msg)
            time.sleep(0.0001)

        self.manager.detect_hotspots()

    def simulate_influencer_spike(self, influencer_id="User_999", num_messages=5000):
        print(f"\n Simulating Influencer Spike with {num_messages} messages ")
        for i in range(num_messages):
            channel_id = f"Channel_{random.randint(1, 5)}"
            content = f"Influencer spam {i}"
            msg = Message(influencer_id, channel_id, content)
            msg.timestamp = time.time()
            self.manager.send_message(msg)
            time.sleep(0.0001)

        self.manager.detect_hotspots()

    def simulate_viral_event(self, channel_id="Cricket_Final", num_messages=10000):
        print(
            f"\n Simulating Viral Event in {channel_id} with {num_messages} messages "
        )
        for i in range(num_messages):
            user_id = f"User_{random.randint(1, 10000)}"
            content = f"Viral message {i}"
            msg = Message(user_id, channel_id, content)
            msg.timestamp = time.time()
            self.manager.send_message(msg)
            time.sleep(0.0001)

        self.manager.detect_hotspots()

    def test_cross_shard_query(self, channel_id, n=10):
        print(f"\n Testing Cross-Shard Query for channel '{channel_id}' ")
        results = self.manager.get_last_10_messages(channel_id)
        print(f"Retrieved {len(results)} messages:")
        for msg in results:
            print(f"  [{msg.user_id}] {msg.content}")
        return results

    def simulate_shard_failure(self, shard_id):
        print(f"\n Simulating Shard {shard_id} Failure ")
        self.manager.disable_shard(shard_id)

        lost_count = 0
        saved_count = 0

        for i in range(1000):
            user_id = f"User_{random.randint(1, 100)}"
            channel_id = "Emergency_Channel"
            content = f"Emergency message {i}"
            msg = Message(user_id, channel_id, content)
            msg.timestamp = time.time()

            if self.manager.send_message(msg):
                saved_count += 1
            else:
                lost_count += 1

        print(f"Messages saved: {saved_count}")
        print(f"Messages lost: {lost_count}")

    def demonstrate_resharding(self):
        print(f"\n Demonstrating Resharding Problem ")

        manager_3 = HashShardManager(3)
        manager_10 = HashShardManager(10)

        test_messages = []
        for i in range(100):
            user_id = f"User_{random.randint(1, 10)}"
            channel_id = "Test_Channel"
            content = f"Test message {i}"
            msg = Message(user_id, channel_id, content)
            test_messages.append(msg)
            manager_3.send_message(msg)

        for msg in test_messages:
            manager_10.send_message(msg)

        print("Distribution with 3 shards:")
        manager_3.show_shard_stats()

        print("\nDistribution with 10 shards:")
        manager_10.show_shard_stats()

        print(
            "\nPROBLEM: Same messages going to different shards when shard count changes!"
        )
        print("This means all historical data would be inaccessible after scaling!")


def run_final_analysis():
    print("=" * 60)
    print("FINAL SYSTEM ANALYSIS - DAY 10")
    print("=" * 60)

    system = FinalSystem(num_shards=3)

    system.simulate_normal_day(num_messages=500)

    system.simulate_influencer_spike(num_messages=2000)

    system.simulate_viral_event(num_messages=5000)

    system.test_cross_shard_query("Cricket_Final", n=10)

    system.simulate_shard_failure(shard_id=0)

    system.demonstrate_resharding()

    print("\n" + "=" * 60)
    print("ASSIGNMENT COMPLETE!")
    print("=" * 60)
    print("""
Summary of Key Findings:
1. User-Based Sharding: Fails when users have uneven activity
2. Channel-Based Sharding: Fails during viral events  
3. Hash-Based Sharding: Best distribution but cross-shard queries are expensive
4. Shard Failure: Always loses 1/N of messages
5. Resharding: Breaks all existing routing

The final system successfully demonstrates all these concepts!
""")


if __name__ == "__main__":
    run_final_analysis()
