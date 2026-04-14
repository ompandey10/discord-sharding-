import sys
import os
import time

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day8_advanced.advanced_manager import AdvancedShardManager


class QueryShardManager(AdvancedShardManager):
    def get_last_10_messages(self, channel_id):
        print(f"\n[QUERY] User requested the last 10 messages for '{channel_id}'")

        all_found_messages = []
        shards_checked = 0

        for shard in self.shards:
            if not shard.is_active:
                continue

            shards_checked += 1

            for msg in shard.messages:
                if msg.channel_id == channel_id:
                    all_found_messages.append(msg)

        print(
            f"  -> To find these, the manager had to physically search through {shards_checked} different shards!"
        )

        all_found_messages.sort(key=lambda m: m.timestamp, reverse=True)

        last_10 = all_found_messages[:10]

        return list(reversed(last_10))
