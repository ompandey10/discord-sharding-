import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from day4_shards_intro.shards import ShardManager


class ChannelShardManager(ShardManager):
    def get_shard(self, channel_id):
        numeric_id = sum(ord(char) for char in channel_id)

        shard_index = numeric_id % len(self.shards)

        return self.shards[shard_index]

    def send_message(self, message):
        target_shard = self.get_shard(message.channel_id)
        target_shard.store(message)
