from app import MLDetectionEngine, ThreatDetectionEngine, NetworkPacket
from datetime import datetime

ml = MLDetectionEngine()
engine = ThreatDetectionEngine(ml)
for index in range(12):
    packet = NetworkPacket(
        timestamp=datetime.now(),
        src_ip='10.0.0.10',
        dst_ip='8.8.4.4',
        protocol='TCP',
        src_port=50000 + index,
        dst_port=4444 if index >= 9 else 443,
        packet_size=8000 if index >= 9 else 200,
        ttl=64,
        flags='S',
    )
    features = {
        'packet_size': packet.packet_size,
        'frequency': engine._get_packet_rate(packet.src_ip),
        'ttl': packet.ttl,
        'dst_port': packet.dst_port,
        'protocol': packet.protocol,
        'src_ip': packet.src_ip,
        'dst_ip': packet.dst_ip,
    }
    score, is_anom = ml.detect_anomaly(features)
    print(index, features['packet_size'], features['frequency'], features['dst_port'], score, is_anom)
    alerts = engine.analyze_packet(packet)
    print('alerts', [(a.attack_type.value, a.description) for a in alerts])
