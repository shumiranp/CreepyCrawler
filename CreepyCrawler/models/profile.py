
# models/profile.py

from dataclasses import dataclass, field
from uuid import uuid4

from models.identifier import Identifier


@dataclass
class Profile:

    name: str

    profile_id: str = field(
        default_factory=lambda: str(uuid4())
    )

    identifiers: list[Identifier] = field(
        default_factory=list
    )

    def add_identifier(self, identifier: Identifier):

        self.identifiers.append(identifier)
