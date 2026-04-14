import sys
import os
import hashlib

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day4_shards_intro.shards import ShardManager


class HashShardManager(ShardManager):
    def get_shard(self, message):
        unique_string = f"{message.user_id}_{message.channel_id}_{message.content}"

        hash_number = int(hashlib.md5(unique_string.encode()).hexdigest(), 16)

        shard_index = hash_number % len(self.shards)

        return self.shards[shard_index]

    def send_message(self, message):
        target_shard = self.get_shard(message)
        target_shard.store(message)
