from dataclasses import dataclass, field
from datetime import date

VALID_STATUSES = {"applied", "interview", "offer", "rejected"}

def validate_status(status: str) -> str:
    cleaned = status.strip().lower()
    if cleaned not in VALID_STATUSES:
        raise ValueError(f"Invalid status {status!r}. Must be one of {sorted(VALID_STATUSES)}")
    return cleaned

@dataclass
class Application:
    company : str
    role : str
    status : str = "applied"
    applied_on : date = field(default_factory=date.today)


    def __post_init__(self) -> None:
        self.company = self.company.strip()
        self.role = self.role.strip()
        self.status = validate_status(self.status)

        if not self.company or not self.role:
            raise ValueError("Company or role cannot be empty")