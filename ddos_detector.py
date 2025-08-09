import time
from collections import defaultdict
import logging
from datetime import datetime
import socket
import threading

class DDoSDetector:
    def __init__(self, threshold=100, time_window=1, block_duration=300):
        """
        Initialize DDoS detector
        threshold: Maximum number of requests allowed per time window
        time_window: Time window in seconds to count requests
        block_duration: How long to block suspicious IPs (in seconds)
        """
        self.threshold = threshold
        self.time_window = time_window
        self.block_duration = block_duration
        self.ip_requests = defaultdict(list)
        self.blocked_ips = set()
        self.lock = threading.Lock()
        
        # Set up logging
        logging.basicConfig(
            filename='ddos_detector.log',
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        
    def is_ip_blocked(self, ip):
        """Check if an IP is currently blocked"""
        with self.lock:
            return ip in self.blocked_ips
    
    def add_request(self, ip):
        """Record a request from an IP address"""
        current_time = time.time()
        
        if self.is_ip_blocked(ip):
            return False
            
        with self.lock:
            # Remove old requests outside the time window
            self.ip_requests[ip] = [req_time for req_time in self.ip_requests[ip]
                                  if current_time - req_time <= self.time_window]
            
            # Add new request
            self.ip_requests[ip].append(current_time)
            
            # Check if number of requests exceeds threshold
            if len(self.ip_requests[ip]) > self.threshold:
                self.block_ip(ip)
                logging.warning(f"DDoS attack detected from {ip}. IP has been blocked.")
                return False
                
        return True
    
    def block_ip(self, ip):
        """Block an IP address"""
        with self.lock:
            self.blocked_ips.add(ip)
            threading.Timer(self.block_duration, self.unblock_ip, args=[ip]).start()
        
    def unblock_ip(self, ip):
        """Unblock an IP address after block duration"""
        with self.lock:
            if ip in self.blocked_ips:
                self.blocked_ips.remove(ip)
                logging.info(f"IP {ip} has been unblocked")

def monitor_network(port=8080):
    """
    Monitor network traffic on specified port
    """
    detector = DDoSDetector(threshold=50, time_window=1, block_duration=60)
    
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind(('0.0.0.0', port))
    server_socket.listen(5)
    
    print(f"DDoS detection server listening on port {port}")
    logging.info(f"Server started on port {port}")
    
    while True:
        try:
            client_socket, address = server_socket.accept()
            ip = address[0]
            
            if detector.add_request(ip):
                # Handle legitimate request
                response = "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\nContent-Length: 8\r\n\r\nWelcome!"
                client_socket.send(response.encode())
            else:
                # Request blocked
                response = "HTTP/1.1 403 Forbidden\r\nContent-Type: text/plain\r\nContent-Length: 13\r\n\r\nAccess denied"
                client_socket.send(response.encode())
                
            client_socket.close()
            
        except Exception as e:
            logging.error(f"Error: {str(e)}")

if __name__ == "__main__":
    try:
        monitor_network()
    except KeyboardInterrupt:
        print("\nShutting down DDoS detection server...")
        logging.info("Server shutdown")
