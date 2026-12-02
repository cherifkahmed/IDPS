from scapy.all import sniff, IP, TCP

pkt = sniff(count=10)

print(pkt[2].command())
