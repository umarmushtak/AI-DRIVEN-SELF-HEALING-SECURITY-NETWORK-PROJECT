from scapy.all import sniff, IP
from detector import is_anomalous
from response import block_ip_and_log

def process_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src

        # Example features (you can make this more advanced)
        feature_vector = [len(packet)] * 78

        if is_anomalous(feature_vector):
            print(f"[ALERT] Anomaly from {src_ip}")
            block_ip_and_log(src_ip, "Live packet anomaly")

def start_sniffing():
    print("[SYSTEM] Live packet sniffing started...")
    sniff(filter="ip", prn=process_packet, store=0)
