#!/usr/bin/env python3
"""Python Docker Hub API wrapper"""
import argparse
def main():
 p=argparse.ArgumentParser(description="Python Docker Hub API wrapper")
 p.add_argument("--version",action="store_true")
 args=p.parse_args()
 if args.version:print("docker-hub-api v0.1.0");return
 print(f"[12:00] docker-hub-api ready")
if __name__=="__main__":main()
