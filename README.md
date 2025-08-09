# DDoS Detection Script

A Python-based DDoS (Distributed Denial of Service) detection and prevention tool that monitors incoming network traffic and automatically blocks suspicious IP addresses.

## Features

- Real-time traffic monitoring
- Configurable request thresholds
- Automatic IP blocking and unblocking
- Thread-safe implementation
- Detailed logging system
- HTTP server implementation
- Simple but effective protection mechanism

## How It Works

The script implements a basic HTTP server with DDoS protection using the following mechanisms:

1. **Request Tracking**: 
   - Monitors incoming requests from each IP address
   - Maintains a time-windowed history of requests
   - Uses thread-safe operations for concurrent access

2. **DDoS Detection**:
   - Default threshold: 50 requests per second per IP
   - Configurable time window (default: 1 second)
   - Automatic cleanup of old request records

3. **Protection Mechanism**:
   - Automatically blocks IPs that exceed the threshold
   - Default block duration: 60 seconds
   - Automatic unblocking after the block duration expires

## Configuration

The following parameters can be configured in the `DDoSDetector` class:

```python
detector = DDoSDetector(
    threshold=50,     # Maximum requests per time window
    time_window=1,    # Time window in seconds
    block_duration=60 # How long to block IPs (in seconds)
)
```

The server listens on port 8080 by default, which can be changed in the `monitor_network` function.

## Requirements

- Python 3.x
- Standard Python libraries (no external dependencies):
  - `socket`
  - `threading`
  - `logging`
  - `collections`
  - `time`
  - `datetime`

## Usage

1. Start the server:
   ```bash
   python ddos_detector.py
   ```

2. The script will:
   - Start listening on port 8080
   - Create a log file (`ddos_detector.log`)
   - Begin monitoring incoming connections

3. Response Codes:
   - Normal requests receive a "200 OK" with "Welcome!" message
   - Blocked requests receive a "403 Forbidden" with "Access denied" message

## Logging

All events are logged to `ddos_detector.log` with the following information:
- Timestamp
- Log level (INFO/WARNING/ERROR)
- Event description (server start, IP blocks, unblocks, etc.)

## Testing

You can test the DDoS protection using various methods:

1. **Normal Request**:
   ```python
   import http.client
   conn = http.client.HTTPConnection('localhost', 8080)
   conn.request('GET', '/')
   response = conn.getresponse()
   print(response.read().decode())
   ```

2. **Simulated Attack**:
   ```python
   # Warning: This will trigger the DDoS protection
   import http.client
   conn = http.client.HTTPConnection('localhost', 8080)
   [conn.request('GET', '/') for _ in range(60)]
   ```

## Limitations & Production Considerations

This is a basic implementation for educational purposes. For production environments, consider:

1. **Enhanced Security**:
   - IP whitelisting
   - More sophisticated detection algorithms
   - Additional metrics (bandwidth, request patterns)
   - Protection against IP spoofing

2. **Performance**:
   - Load balancing
   - Distributed detection
   - Database storage for persistent blocking
   - Memory optimization for large-scale tracking

3. **Additional Features**:
   - API endpoints for management
   - Real-time monitoring dashboard
   - Alert notifications
   - Rate limiting by paths/endpoints

4. **Enterprise Solutions**:
   - Consider using established DDoS protection services
   - Implement at network level
   - Use cloud provider's DDoS protection

## License

This script is provided for educational purposes. Use at your own risk.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.
