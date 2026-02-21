from scapy.all import sniff, IP, TCP, UDP, DNS
import re

# --------- REDACTION ---------

def mask_ip(ip):
    parts = ip.split(".")
    return f"{parts[0]}.{parts[1]}.{parts[2]}.xxx"

def redact_sensitive(text):
    text = re.sub(r'[\w\.-]+@[\w\.-]+', '[REDACTED_EMAIL]', text)
    text = re.sub(r'password=\w+', 'password=[REDACTED]', text)
    text = re.sub(r'token=\w+', 'token=[REDACTED]', text)
    return text

# --------- PACKET PROCESSOR ---------

def process_packet(packet):

    if IP in packet:
        src = mask_ip(packet[IP].src)
        dst = mask_ip(packet[IP].dst)

        print(f"\nPacket: {src} → {dst}")

        if TCP in packet:
            print("Protocol: TCP")

        elif UDP in packet:
            print("Protocol: UDP")

        if packet.haslayer(DNS):
            dns = packet[DNS]
            if dns.qr == 0:
                domain = dns.qd.qname.decode()
                print("DNS Query:", redact_sensitive(domain))

print("Sniffing ONLY loopback traffic (safe mode)...")

sniff(
    iface="lo0",   # Mac loopback
    prn=process_packet,
    count=25,
    filter="tcp or udp"
)