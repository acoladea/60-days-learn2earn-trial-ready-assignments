TARGET = 60
LEARNER_IDS = ["ST-001", "ST-002", "ST-003", "ST-004"]


def report_progress(minutes: int, name: str, learner_id: str) -> str | None:
    if name.strip() == "":
        return None
    if minutes <= 0:
        return None
    if learner_id not in LEARNER_IDS:
        return None
    if minutes >= TARGET:
        return "target achieved"

    return "in progress"


