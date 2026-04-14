import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(os.path.dirname(__file__))

from day4_shards_intro.shards import ShardManager


class UserShardManager(ShardManager):
    def get_shard(self, user_id):
        try:
            numeric_id = int(str(user_id).split("_")[1])
        except:
            numeric_id = hash(user_id)

        shard_index = numeric_id % len(self.shards)

        return self.shards[shard_index]

    def send_message(self, message):
        target_shard = self.get_shard(message.user_id)
        target_shard.store(message)
