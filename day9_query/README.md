# Day 9: Cross-Shard Querying

## What We Built

After sending messages across shards using hashing, we added a `QueryShardManager` to retrieve data from all shards.

## The Process

To answer a query like “last 10 messages from a channel,” the system must:

* Check each shard
* Collect matching messages
* Merge and sort them by timestamp
* Return the latest results

## The Problem

Since related messages are spread out, every query accesses all shards. This slows down reads and increases costs as the number of shards increases.

## Conclusion

Hashing speeds up writing and keeps it balanced, but reading becomes expensive due to the scatter-gather process. Scaling to many shards would greatly raise query time.

## How to Run

Run:  
`python3 test_query.py`

You’ll see messages retrieved from multiple shards and placed in the correct order.
