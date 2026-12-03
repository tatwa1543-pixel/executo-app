import zmq

# Connect to MT5
context = zmq.Context()
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5555")

def send_trade(action, symbol, lots, sl, tp):
    command = f"{action}|{symbol}|{lots}|{sl}|{tp}"
    print(f"Sending to MT5: {command}")
    
    socket.send_string(command)
    
    # Wait for MT5 to reply
    response = socket.recv_string()
    print(f"MT5 Reply: {response}")

# Test command
send_trade("BUY", "EURUSD", 0.1, 20, 40)