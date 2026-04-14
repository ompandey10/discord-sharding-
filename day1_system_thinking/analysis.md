# what is everyone arrives at the same time?
## The Case

Imagine your chat app as a food delivery app during a sudden flash sale.
 On regular days, orders come in steadily, and everything runs smoothly. But then
 a popular discount appears. 

Around 40,000 to 60,000 users open the app within minutes, and most of them
 try to order the same popular item.

## Why Things Break

### Limited Capacity

Every message or request is like an order the system must process. When too many
 come at once, the server lacks enough power or memory. This results in slow responses or crashes.

### Hotspot Overload

Since most users target the same chat channel, all requests build up in one spot.
 This creates a queue, which increases delays and causes lag or timeouts.

### Entry Bottleneck

All users connect through a single entry point, or server. When thousands try to
 connect at the same time, it becomes overwhelmed. This leads to failed or slow connections.

## Core Idea

A single server is like one kitchen handling all orders. It works well under normal
 conditions but fails during busy times. To manage sudden demand, you need multiple
 servers and a way to spread out the traffic so no single point becomes overloaded.
