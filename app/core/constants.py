APPLICATION_STATUSES = {
    "Applied",
    "Interviewing",
    "Offered",
    "Rejected",
    "Withdrawn"
}


ALLOWED_TRANSITIONS = {
    "Applied": {"Interviewing", "Rejected", "Withdrawn"},
    "Interviewing": {"Offered", "Rejected", "Withdrawn"},
    "Offered": {"Accepted", "Rejected"},
    "Rejected": set(),
    "Withdrawn": set()
}
