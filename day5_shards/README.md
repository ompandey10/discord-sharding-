# Day 5: User-Based Sharding (The Influencer Problem)

## What We Built

We added a routing rule to assign each user to a fixed shard based on their ID (`UserShardManager`). This makes sure every user always writes to the same shard.

## What Went Right

For normal users, distribution looked balanced. Messages were spread fairly evenly across shards.

## What Went Wrong

Issues came up when one user sent a huge number of messages. Since all their data had to go to one shard, that shard became overloaded while others mostly sat idle.

### Result

* One shard: flooded with thousands of messages
* Other shards: barely used

## Conclusion

User-based sharding can lead to imbalance if some users are much more active than others. Load is not evenly shared, so we need a better routing strategy.

## How to Run

Run:
`python3 test_influencer.py`

You’ll see one shard overloaded while others are underused.
