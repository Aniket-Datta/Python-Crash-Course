# Send messages from one list to another, emptying the first
def send_messages(unsent, sent):
    while unsent:
        message = unsent.pop(0)
        print(f"Sending: {message}")
        sent.append(message)


messages = ["hi", "running late", "see you soon"]
sent_messages = []

# Run once with a COPY so the original list is kept
send_messages(messages[:], sent_messages)
print("Original kept:", messages)
print("Sent:", sent_messages)

# Run again with the real list (it gets emptied)
send_messages(messages, [])
print("Original now:", messages)
