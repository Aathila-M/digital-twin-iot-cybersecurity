import random

def generate_traffic(attack_type=None):

    if attack_type == "DoS":
        return {
            "packet_size": random.randint(1200, 1500),
            "packet_rate": random.randint(900, 1500),
            "protocol": 0,
            "duration": round(random.uniform(1.5, 3.0), 2),
            "attack_type": "DoS"
        }

    elif attack_type == "Port Scan":
        return {
            "packet_size": random.randint(50, 150),
            "packet_rate": random.randint(400, 800),
            "protocol": 1,
            "duration": round(random.uniform(0.05, 0.3), 2),
            "attack_type": "Port Scan"
        }

    else:
        return {
            "packet_size": random.randint(200, 800),
            "packet_rate": random.randint(50, 300),
            "protocol": random.choice([0, 1]),
            "duration": round(random.uniform(0.1, 0.6), 2),
            "attack_type": "Normal"
        }
