# Distributed Caching Patterns
Cache-aside loads data lazily on a miss and stores it in Redis with a TTL.
Setting a random jitter on TTL values prevents cache stampedes when many keys expire together.
Write-through caching keeps the database and cache synchronized at the cost of higher write latency.
