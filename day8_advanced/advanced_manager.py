import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day7_hash_shard.strategies import HashShardManager


class AdvancedShardManager(HashShardManager):
    def __init__(self, num_shards):
        super().__init__(num_shards)

        for shard in self.shards:
            shard.is_active = True

    def send_message(self, message):
        target_shard = self.get_shard(message)

        if not target_shard.is_active:
            return False

        target_shard.store(message)
        return True

    def detect_hotspots(self):
        total_messages = sum(len(s.messages) for s in self.shards)
        if total_messages == 0:
            return

        print("\n[SECURITY CAMERA] Hotspot Detection Scan:")
        for shard in self.shards:
            load_percentage = (len(shard.messages) / total_messages) * 100
            print(
                f"Server {shard.id} is managing {load_percentage:.1f}% of the workload."
            )

            if load_percentage > 50:
                print(
                    f"  --> [WARNING] HOTSPOT DETECTED! Server {shard.id} is dangerously overloaded! <--"
                )

    def disable_shard(self, shard_id):
        print(
            f"\n[DISASTER] Server {shard_id} just crashed! Turning off the 'OPEN' sign."
        )
        for shard in self.shards:
            if shard.id == shard_id:
                shard.is_active = False
                break
