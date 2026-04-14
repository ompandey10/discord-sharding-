class Shard:
    def __init__(self, shard_id):
        self.id = shard_id
        self.messages = []

    def store(self, message):
        self.messages.append(message)


class ShardManager:
    def __init__(self, num_shards):
        self.shards = [Shard(i) for i in range(num_shards)]

    def send_message(self, message):
        pass

    def show_shard_stats(self):
        for shard in self.shards:
            print(f"Shop (Shard) {shard.id} has {len(shard.messages)} notes.")
