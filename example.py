def deliveries(events):
    pending = []
    for event in events:
        if event == "rollback":
            return []
        if event == "commit":
            return pending
        pending.append(event)
    return []


if __name__ == "__main__":
    assert deliveries(["receipt-7", "commit"]) == ["receipt-7"]
    assert deliveries(["receipt-7", "rollback"]) == []
    assert deliveries(["receipt-7"]) == []
    print("All examples passed")
