# Day 7: Hash-Based Sharding (The Math Approach)

## What We Built

We introduced hash-based routing (`HashShardManager`). Instead of using just user or channel, we hash message data (user, channel, content, timestamp) and use the result to pick a shard.

## What Went Right

This approach distributes messages almost randomly. It creates a very even load across shards, even with heavy users or viral channels. Both earlier problems are handled well.

## The Catch

Since messages from the same channel are scattered across shards, fetching recent messages for one channel becomes harder. Data is balanced but not grouped.

## Conclusion

Hash-based sharding solves load imbalance and hotspots. However, it makes querying more complex since related data is split across shards.

## How to Run

Run:  
`python3 test_hashing.py`

You’ll see an even distribution across shards, even under uneven load.
