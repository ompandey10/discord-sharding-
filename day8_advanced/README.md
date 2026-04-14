# Day 8: Systems Evolution (Stress & Failure)

## What We Built

We upgraded to an `AdvancedShardManager` with:

* **Hotspot detection** to monitor load across shards
* **Failure simulation** to mimic a shard going down

## What Happened

### Normal + Spike

Under normal load and even during a large spike, hashing kept distribution balanced (about 33% per shard). Everything worked as expected.

### Failure Scenario

When one shard was shut down during traffic, the system kept sending messages to it. Since hashing doesn’t check shard availability, those messages were lost.

### Result

* Active shards handled their share correctly
* A large portion of messages sent to the failed shard were dropped

## Conclusion

Hashing solves distribution but is weak in real-world situations. If a shard fails or the system changes size, data loss can happen unless routing changes dynamically.

## How to Run

Run:
`python3 stress_test.py`

You’ll see a balanced load during spikes, followed by message loss after a shard failure.
