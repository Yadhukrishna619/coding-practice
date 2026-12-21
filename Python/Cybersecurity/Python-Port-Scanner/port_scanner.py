
import socket


def scan_port(target, port):
    """
    Check whether a TCP port is open or closed.
    """

    try:
        # Create a TCP socket and close it automatically
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:

            # Set connection timeout
            sock.settimeout(1)

            # Attempt connection
            result = sock.connect_ex((target, port))

            if result == 0:
                return "OPEN"
            else:
                return "CLOSED"

    except socket.error:
        return "ERROR"


def main():
    print("=" * 40)
    print("       PYTHON PORT SCANNER")
    print("=" * 40)

    # Scan only your own computer
    target = "127.0.0.1"

    # List of TCP ports to scan
    ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080]

    print(f"\nTarget: {target}")
    print("\nStarting scan...\n")

    # Scan each port
    for port in ports:
        status = scan_port(target, port)
        print(f"Port {port:<5}: {status}")

    print("\n" + "=" * 40)
    print("          SCAN COMPLETED")
    print("=" * 40)


if __name__ == "__main__":
    main()
