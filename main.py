"""
Project: AETHER-6G-THZ | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.thz_ris_isac_engine import Aether6GTelecomEngine

if __name__ == "__main__":
    eng = Aether6GTelecomEngine()
    print("THz LINK BUDGET:", eng.compute_thz_channel_capacity())
    print("ISAC RADAR:", eng.evaluate_isac_joint_sensing())
    print("QKD SECURITY:", eng.evaluate_qkd_backhaul())
