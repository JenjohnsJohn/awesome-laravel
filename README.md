# Awesome Laravel queues

Choose when to dispatch a receipt job.

## Decision

Dispatching inside a transaction can let a fast worker read an order before it commits. Compare a queued job using afterCommit() with a queued listener configured for post-commit delivery. For a durable handoff across a process crash, evaluate a transactional outbox.

## Reading path

1. [Find job dispatch settings](https://laravel.com/docs/12.x/queues)
2. [Check listener timing](https://laravel.com/docs/12.x/events)
3. [Trace commit and rollback](https://laravel.com/docs/12.x/database)

## Reproduce the example

Run `python3 example.py` with Python 3.11 or later. Each assertion below runs offline. A successful run prints `All examples passed`.

```python
def deliveries(events):
    pending = []
    for event in events:
        if event == "rollback":
            return []
        if event == "commit":
            return pending
        pending.append(event)
    return []

assert deliveries(["receipt-7", "commit"]) == ["receipt-7"]
assert deliveries(["receipt-7", "rollback"]) == []
assert deliveries(["receipt-7"]) == []
```

## Limitations

A single outer transaction is modeled. A worker can retry after dispatch, so protect the send with a persistent idempotency key. CI checks the Python reference behavior only. External pages and framework integrations require separate verification.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
