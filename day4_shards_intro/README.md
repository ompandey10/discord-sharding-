# Day 4: Opening More Shops (Sharding)

## What We Built

To address the single-server problem, we split storage into three smaller parts, called shards.

Shard shards.py: Each one stores its own messages separately.
ShardManager: This component decides which shard should receive a message.

## The Problem

Currently, there’s no routing logic. When a message comes in, the manager doesn’t know where to send it. As a result, nothing gets stored, and all shards remain empty.

## Bottom Line

We fixed the “one big pile” problem by separating the data, but without a way to distribute messages, the system still isn’t functional.

## How to Run

Run:
`python3 test_shards.py`

You’ll see that no messages are stored in any shard.
