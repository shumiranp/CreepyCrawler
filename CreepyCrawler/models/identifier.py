
# models/identifier.py

from dataclasses import dataclass, field
from uuid import uuid4


@dataclass
class Identifier:

    value: str
    identifier_type: str

    identifier_id: str = field(
        default_factory=lambda: str(uuid4())
    )

    verified: bool = False



