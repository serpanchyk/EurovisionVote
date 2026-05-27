from dataclasses import dataclass


@dataclass
class Contestant:
    id: str
    running_order: int
    country: str
    artist: str
    song: str


@dataclass
class ManagedUser:
    id: str
    username: str
    password: str
    role: str


@dataclass
class SessionUser:
    user_id: str
    display_name: str
    role: str
    management_role: str
