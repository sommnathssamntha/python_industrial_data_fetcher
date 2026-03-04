"""
Industrial Standard Python Data Fetcher
Demonstrates production-ready patterns used at FAANG-level companies.

Key practices you'll master by typing this:
- Proper logging (never use print() in prod)
- pathlib (modern, cross-platform file handling)
- requests.Session + timeout + raise_for_status
- Context managers (auto-cleanup)
- argparse CLI (real tools use this)
- Type hints (seniors expect this)
- Graceful error handling + structured logs
- Timestamped output files
"""

import argparse
import json
import logging
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

import requests

def setup_logging(log_dir: Path) -> logging.Logger:
    """Logging setup as per standard practice"""
    log_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format = "%(asctime)s | %(name)s | %(levelname)-8s | %(message)s",
        datefmt = "%Y-%m-%d :%H:%M:%S",
        handlers=[
            logging.FileHandler(log_dir / "app.log", encoding ="utf-8"),
            logging.StreamHandler()
        ],
    )
    return logging.getLogger("data_fetcher")


def fetch_data(base_url: str, endpoint: str, logger: logging.Logger)->List[Dict[str, Any]]:
    """Web calling pattern with session *(reuse connection)"""
    url = f"{base_url}/{endpoint}"
    logger.info(f"Fetching from {url}")

    session = requests.Session()
    try:
        response = session.get(url, timeout=10)
        response.raise_for_status()
        data: List[Dict[Str, Any]] = response.json()
        logger.info(f"Successfully data fetched. Total size of data is {len(data)}")
        return data
    except requests.exceptions.Timeout:
        logger.error("Request timed out")
        raise
    except requests.exceptions.ConnectionError:
        logger.error("Connection error")
        raise
    except requests.exceptions.HTTPError as e:
        logger.error(f"Http error {response.status_codes : {e}}")
        raise
    except requests.exceptions.JSONDecodeError:
        logger.error("Invalid Json from server")
        raise
    finally:
        session.close()


def save_data(data: List[Dict[str, Any]], filepath:Path, endpoint:str, logger: logging.Logger )->None:
    """File handling never use open without context manager"""
    filepath.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H_%M_%Y")
    saved_file_path = filepath/f"{timestamp}_{endpoint}.json"
    try:
        with open(saved_file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        logger.info(f"Data saved in {saved_file_path}")
    except IOError as e:
        logger.error("Failed to write {e}")
        raise



def main() -> None:
    """Entry point with CLI"""
    parser = argparse.ArgumentParser(
        description="Production-ready data fetcher",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("--endpoint", type=str, default="posts", help="API endpoint (posts/todos/users)")
    parser.add_argument("--limit", type=int, default=None,help="Limit records for testing")
    args =parser.parse_args()

    base_dir = Path(__file__).parent.resolve()
    log_dir = base_dir/"logs"
    data_dir = base_dir/"data"

    logger = setup_logging(log_dir)
    logger.info("="*60)
    logger.info("Starting Industrial Data Fetcher")
    logger.info("="*60)


    BASE_URL =  "https://jsonplaceholder.typicode.com"

    try:
        raw_data = fetch_data(BASE_URL, args.endpoint, logger)

        if args.limit is not None:
            raw_data= raw_data[: args.limit]
            logger.info(f"Sliced to first {args.limit} records for testing")
        
        save_data(raw_data,data_dir, args.endpoint, logger)
        logger.info("🎉 All done — script completed successfully!")
    
    except Exception as e:
        logger.critical(f"Unexpected failure {e}")
    

if __name__=="__main__":
    main()

