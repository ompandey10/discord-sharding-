# Day 3: Scaling Awareness (What happens when things grow?)

## The Experiment

We tested our single server by simulating about 50,000 users all sending messages to one busy
channel using `load_simulator.py`.

## Observations

### 1. Fast Writes, Growing Risk

Adding messages remained quick, but memory usage increased rapidly. Since everything is stored
 in one in-memory list, it expands without limits. If the server crashes, all data is lost immediately.

### 2. Slow Searching

Finding a specific message became slower. The system has to scan the entire list, so as the number
 of messages grows into the hundreds of thousands or more, search time increases a lot.

## Bottom Line

A single in-memory list doesn’t scale. It leads to high memory usage, the risk of total data loss,
 and slower operations over time. Messages need to be split and stored more efficiently instead of
 being kept in one large collection.

## How to Run

Run:
`python3 load_simulator.py`

You’ll notice memory increasing and operations slowing as the number of messages grows.
