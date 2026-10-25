#!/usr/bin/env python3
import subprocess
import time
import os
import sys

DEVICE_ID = "00008120-00111CEE22A0C01E"
APP_ID = "org.nxnative.acnh.hieu"
STAGING_DIR = "/tmp/staging_romfs_mod"

def run_devicectl(cmd, retries=3):
    for attempt in range(1, retries + 1):
        print(f"Executing (attempt {attempt}/{retries}): {cmd}")
        res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if res.returncode == 0:
            print("Success.")
            return True
        else:
            print(f"Failed: {res.stderr.strip() or res.stdout.strip()}")
            time.sleep(2)
    return False

def main():
    message_files = [f for f in os.listdir(f"{STAGING_DIR}/Message") if f.endswith(".sarc.zs")]
    print(f"Total Message files to deploy: {len(message_files)}")
    
    for f in message_files:
        src = f"{STAGING_DIR}/Message/{f}"
        dst = f"Documents/romfs_mod/Message/{f}"
        cmd = f'xcrun devicectl device copy to --device {DEVICE_ID} --domain-type appDataContainer --domain-identifier {APP_ID} --source "{src}" --destination "{dst}"'
        if not run_devicectl(cmd):
            print(f"Error copying {f}")
            sys.exit(1)
            
    # System/Resource/ResourceSizeTable.srsizetable
    src_rstc = f"{STAGING_DIR}/System/Resource/ResourceSizeTable.srsizetable"
    dst_rstc = "Documents/romfs_mod/System/Resource/ResourceSizeTable.srsizetable"
    cmd = f'xcrun devicectl device copy to --device {DEVICE_ID} --domain-type appDataContainer --domain-identifier {APP_ID} --source "{src_rstc}" --destination "{dst_rstc}"'
    if not run_devicectl(cmd):
        print("Error copying ResourceSizeTable.srsizetable")
        sys.exit(1)

    print("\nAll files deployed successfully!")

if __name__ == "__main__":
    main()
