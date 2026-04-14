# Day 2: The Basic System

## What We Built

We created a simple chat system with three parts:

1. **Message Model (`models.py`)**. This defines a message, including the sender, channel, and text.
2. **Server (`server.py`)**. This is a single server that keeps all messages in one list.
3. **Test (`main.py`)**. This simulates 10 users sending messages to one channel.

## Observations

So far, everything works well. All messages are stored, the counts are correct, and responses are quick
 because the load is very small.

However, this is misleading. It works only because the system is managing a very small number of users.
 The same setup would have trouble with real-world traffic.

## How to Run

Run:
`python3 main.py`

You will see messages from 10 users along with a final count confirming that all were stored.
