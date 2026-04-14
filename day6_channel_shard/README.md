# Day 6: Channel-Based Sharding (The Viral Topic Problem)

## What We Built

We changed our routing rule to use the channel instead of the user in `ChannelShardManager`. Each channel is assigned to a specific shard, and all its messages go there.

## What Went Right

This fixed the previous issue. If a highly active user sends messages across different channels, the load is spread across multiple shards.

## What Went Wrong

The system struggled when many users focused on a single channel. During a simulated viral event, thousands of users sent messages to one channel, which routed everything to one shard.

### Result

* One shard: overloaded with most messages
* Other shards: mostly idle

## Conclusion

Channel-based sharding avoids user imbalance but creates hotspots when one channel becomes extremely popular. The load is still uneven, so this approach isn’t enough by itself.

## How to Run

Run:  
`python3 test_viral_channel.py`

You’ll see a balanced load initially, then one shard becomes overwhelmed during the spike.
