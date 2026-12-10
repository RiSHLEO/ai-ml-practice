from collections import Counter
from pathlib import Path
from dataclasses import asdict
from datetime import date
import json
from models import Application
from models import Application, validate_status

class ApplicationNotFoundError(KeyError):
    pass

class ApplicationTracker:
    def __init__(self) -> None:
        self.applications: list[Application] = []

    def __len__(self) -> int:
        return len(self.applications)

    def add(self, application: Application) -> None:
        for app in self.applications:
            if app.company == application.company and app.role == application.role:
                raise ValueError(f"Application for {application.role} at {application.company} already exists.")
        self.applications.append(application)

    def find(self, company: str) -> Application:
        for app in self.applications:
            if app.company == company:
                return app
        raise ApplicationNotFoundError(f"No application found for {company}")

    def update_status(self, company: str, new_status: str) -> None:
            app = self.find(company)
            app.status = validate_status(new_status)

    def count_by_status(self) -> dict[str, int]:
        return dict(Counter(app.status for app in self.applications))

    def save(self, path: Path) -> None:
        records = []
        for app in self.applications:
            record = asdict(app)
            record["applied_on"] = app.applied_on.isoformat()
            records.append(record)

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(records, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: Path) -> "ApplicationTracker":
        records = json.loads(path.read_text(encoding="utf-8"))

        application_log = cls()
        for record in records:
            record["applied_on"] = date.fromisoformat(record["applied_on"])
            application_log.add(Application(**record))
        return application_log