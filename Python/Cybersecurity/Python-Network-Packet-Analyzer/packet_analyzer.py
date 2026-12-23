
from scapy.all import rdpcap, IP, TCP, UDP, ICMP
from collections import Counter
from pathlib import Path


def analyze_packets(file_path):
    """Read and analyze packets from a PCAP file."""

    try:
        packets = rdpcap(file_path)

    except FileNotFoundError:
        print("\nError: PCAP file not found.")
        return

    except Exception as error:
        print(f"\nError reading PCAP file: {error}")
        return

    protocol_count = Counter()
    source_ips = Counter()
    destination_ips = Counter()

    print("\n" + "=" * 55)
    print("             NETWORK PACKET ANALYZER")
    print("=" * 55)

    print(f"\nTotal packets captured: {len(packets)}")


    for packet in packets:

        if IP in packet:
            source = packet[IP].src
            destination = packet[IP].dst

            source_ips[source] += 1
            destination_ips[destination] += 1

            if TCP in packet:
                protocol_count["TCP"] += 1
                protocol_name = "TCP"
                source_port = packet[TCP].sport
                destination_port = packet[TCP].dport

            elif UDP in packet:
                protocol_count["UDP"] += 1
                protocol_name = "UDP"
                source_port = packet[UDP].sport
                destination_port = packet[UDP].dport

            elif ICMP in packet:
                protocol_count["ICMP"] += 1
                protocol_name = "ICMP"
                source_port = "-"
                destination_port = "-"

            else:
                protocol_count["OTHER"] += 1
                protocol_name = "OTHER"
                source_port = "-"
                destination_port = "-"

            print(
                f"\nSource: {source}  ->  Destination: {destination}"
            )
            print(f"Protocol: {protocol_name}")
            print(f"Source Port: {source_port}")
            print(f"Destination Port: {destination_port}")

        else:
            protocol_count["NON-IP"] += 1


    print("\n" + "=" * 55)
    print("                 PACKET STATISTICS")
    print("=" * 55)

    print("\nProtocol Distribution:")

    for protocol, count in protocol_count.items():
        print(f"{protocol:<10}: {count}")

    print("\nTop Source IP Addresses:")

    for ip, count in source_ips.most_common(5):
        print(f"{ip:<20}: {count} packets")

    print("\nTop Destination IP Addresses:")

    for ip, count in destination_ips.most_common(5):
        print(f"{ip:<20}: {count} packets")

    print("\n" + "=" * 55)
    print("                ANALYSIS COMPLETED")
    print("=" * 55)


def main():
    print("=" * 55)
    print("             PYTHON NETWORK PACKET ANALYZER")
    print("=" * 55)

    file_path = input("\nEnter the PCAP file path: ").strip().strip('"')

    if not Path(file_path).is_file():
        print("\nError: File does not exist.")
        return

    analyze_packets(file_path)


if __name__ == "__main__":
    main()
