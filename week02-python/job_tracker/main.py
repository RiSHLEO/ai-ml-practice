import logging
from pathlib import Path

from models import Application
from tracker import ApplicationNotFoundError, ApplicationTracker

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "data" / "applications.json"

new_applications = [
    ("Infosys", "AI Engineer"),
    ("TCS", "ML Engineer"),
    ("Zoho", "GenAI Developer", "Interview"),
    ("Wipro", "Data Analyst", "pending"),
]

status_updates = [
    ("Infosys", "interview"),
    ("Google", "offer"),
]


def main() -> None:
    try:
        tracker = ApplicationTracker.load(DATA_FILE)
    except FileNotFoundError:
        logger.info("No saved data at %s, starting a new tracker", DATA_FILE)
        tracker = ApplicationTracker()
    except ValueError as e:
        logger.error("Could not read %s: %s. Not saving, to protect the file.", DATA_FILE, e)
        return

    print(f"Loaded {len(tracker)} applications")

    for details in new_applications:
        try:
            application = Application(*details)
            tracker.add(application)
        except ValueError as e:
            logger.warning("Skipped %r: %s", details, e)

    for company, new_status in status_updates:
        try:
            tracker.update_status(company, new_status)
        except (ApplicationNotFoundError, ValueError) as e:
            logger.warning("Could not update %s: %s", company, e)

    print(f"Tracking {len(tracker)} applications")
    print("By status:", tracker.count_by_status())

    tracker.save(DATA_FILE)
    logger.info("Saved %d applications to %s", len(tracker), DATA_FILE)


if __name__ == "__main__":
    main()