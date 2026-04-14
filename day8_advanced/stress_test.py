import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day2_basic.models import Message
from day8_advanced.advanced_manager import AdvancedShardManager


def simulate_stress_and_failure():
    print(" Welcome to Day 8! Our New Manager is taking over... ")

    manager = AdvancedShardManager(num_shards=3)

    print("\n[MORNING] A nice normal, sunny morning on our servers...")

    import random

    for i in range(1500):
        user = f"User_{random.randint(1, 1000)}"
        channel = f"Channel_{random.randint(1, 50)}"
        msg = Message(user, channel, "hello normal world")
        manager.send_message(msg)

    print("Let's ask the security guard to scan for hotspots!")
    manager.detect_hotspots()

    print("\n[AFTERNOON] An insane global event happens (The 'Spike')!")

    for i in range(25000):
        user = f"User_{random.randint(1, 10000)}"
        channel = "Global_Event_Channel"
        msg = Message(user, channel, "SPIKE!")
        manager.send_message(msg)

    print("\nChecking the load after the Spike:")
    manager.detect_hotspots()

    print("\n[NIGHT] Disaster Strikes!")
    manager.disable_shard(0)

    print(
        "Now, let's see what happens to the next 5,000 users who try to send messages..."
    )

    dropped_messages = 0
    saved_messages = 0
    for i in range(5000):
        user = f"User_{random.randint(1, 1000)}"
        channel = "Night_Chat"
        msg = Message(user, channel, "Is anyone awake?")

        success = manager.send_message(msg)
        if not success:
            dropped_messages += 1
        else:
            saved_messages += 1

    print("\n The Conclusion ")
    print(f"Messages Safe in Server 1 and 2: {saved_messages}")
    print(
        f"Messages completely LOST forever in the crash of Server 0: {dropped_messages}"
    )

    print("\nWhy did this happen? Because when we have 3 servers, and one goes down,")
    print(
        "approximately 1/3rd of the messages (and 1/3rd of the users) are mathematically"
    )
    print(
        "still ordered to go to the crashed server. Over 1,600 messages just disappeared into thin air!"
    )


if __name__ == "__main__":
    simulate_stress_and_failure()
