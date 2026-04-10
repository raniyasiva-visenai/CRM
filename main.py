import sys
import os
import argparse
from src.core.processor import LeadProcessor
from config.db import DB_CONFIG

def run_worker():
    """
    Starts the LeadProcessor to handle incoming leads from the queue/DB.
    """
    parser = argparse.ArgumentParser(description="CRM Lead Automation Worker")
    parser.add_argument("--max-workers", type=int, default=10, help="Maximum parallel workers (default: 10)")
    args = parser.parse_args()

    print(f"Lead Automation System starting with {args.max_workers} workers...")
    
    # Initialize the processor with the specified worker count
    processor = LeadProcessor(db_config=DB_CONFIG, max_workers=args.max_workers) 
    
    try:
        processor.start()
    except KeyboardInterrupt:
        print("\nSystem shutting down gracefully...")

if __name__ == "__main__":
    run_worker()
