#!/usr/bin/env python3
import os, sys, subprocess, shutil
from omniverse_translator import process_archive
from audit_and_polish import audit_archive
from build_archive import build_single_archive

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_DIR = os.path.join(REPO_ROOT, "output")
APP_MSG_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing/ac_install/Payload/DmIOS.app/romfs/Message"

ALL_ARCHIVES = [
    'Dialog_USen',
    'LayoutMsg_USen',
    'Mail_USen',
    'String_USen',
    'System_USen',
    'TalkFtr_USen',
    'TalkNNpc_USen',
    'TalkObj_USen',
    'TalkSNpc_USen',
    'TalkSys_USen',
    'Tutorials_USen'
]

def run_chain():
    targets = sys.argv[1:] if len(sys.argv) > 1 else ['TalkSNpc_USen', 'TalkNNpc_USen']
    
    # 1. Translate targets
    for arc in targets:
        print(f"\n>>> [AUTO-CHAIN] Translating {arc}...")
        process_archive(arc, max_workers=14)
        print(f">>> [AUTO-CHAIN] Auditing & polishing {arc}...")
        audit_archive(arc)
        print(f">>> [AUTO-CHAIN] Building archive {arc}...")
        build_single_archive(arc)
        # Mirror to DmIOS.app
        src_path = os.path.join(OUTPUT_DIR, f"{arc}.sarc.zs")
        dst_path = os.path.join(APP_MSG_DIR, f"{arc}.sarc.zs")
        if os.path.exists(src_path):
            shutil.copy2(src_path, dst_path)
            print(f">>> [AUTO-CHAIN] Mirrored {arc}.sarc.zs to DmIOS.app RomFS!")
            
    print("\n>>> [AUTO-CHAIN] Running final full audit on ALL archives...")
    for arc in ALL_ARCHIVES:
        audit_archive(arc)
        build_single_archive(arc)
        src_path = os.path.join(OUTPUT_DIR, f"{arc}.sarc.zs")
        dst_path = os.path.join(APP_MSG_DIR, f"{arc}.sarc.zs")
        if os.path.exists(src_path):
            shutil.copy2(src_path, dst_path)
            
    print("\n>>> [AUTO-CHAIN] ALL 11 ARCHIVES FULLY AUDITED, BUILT, AND DEPLOYED!")

if __name__ == '__main__':
    run_chain()
