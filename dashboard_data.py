# MeshWeaver Dashboard Data

peers = {
    "Peer-1": {
        "status": "Active",
        "cpu": 20,
        "ram": 35
    },
    "Peer-2": {
        "status": "Active",
        "cpu": 45,
        "ram": 50
    },
    "Peer-3": {
        "status": "Active",
        "cpu": 15,
        "ram": 25
    },
    "Peer-4": {
        "status": "Failed",
        "cpu": 0,
        "ram": 0
    }
}

tasks = [
    {
        "id": "T001",
        "peer": "Peer-1",
        "status": "Completed"
    },
    {
        "id": "T002",
        "peer": "Peer-2",
        "status": "Running"
    },
    {
        "id": "T003",
        "peer": "Peer-3",
        "status": "Pending"
    },
    {
        "id": "T004",
        "peer": "Peer-4",
        "status": "Failed"
    }
]

network = {
    "Peer-1": ["Peer-2", "Peer-3"],
    "Peer-2": ["Peer-1", "Peer-4"],
    "Peer-3": ["Peer-1"],
    "Peer-4": ["Peer-2"]
}
security_status = {
    "Peer-1": "Secure",
    "Peer-2": "Secure",
    "Peer-3": "Secure",
    "Peer-4": "Not Connected"
}