from scapy.all import sniff

def packet_callback(packet):
    print(f"Packet: {packet.summary()}")
    if packet.haslayer('IP'):
        ip_layer = packet['IP']
        print(f"Source IP: {ip_layer.src}, Destination IP: {ip_layer.dst}, Protocol: {ip_layer.proto}")

sniff(prn=packet_callback, store=0)